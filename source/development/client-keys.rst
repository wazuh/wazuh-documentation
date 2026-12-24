.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Location, file format, and maintenance of the client.keys file, which stores the identity and pre-shared key of each enrolled Wazuh agent.

.. _client-keys:

Client keys file
================

The ``client.keys`` file stores the identity and the pre-shared key of each enrolled Wazuh agent. The key signs the bearer token of every request on the HTTPS agent channel and encrypts the messages of 4.x agents on the legacy channel.

The Wazuh manager keeps one line per agent. Each Wazuh agent keeps its own line, which must match the manager's entry.

File locations
--------------

+------------------------+----------------------------------------------------+
| Component              | Path                                               |
+========================+====================================================+
| Wazuh manager          | ``/etc/wazuh-manager/client.keys``                 |
+------------------------+----------------------------------------------------+
| Wazuh agent on Linux   | ``/var/ossec/etc/client.keys``                     |
+------------------------+----------------------------------------------------+
| Wazuh agent on macOS   | ``/Library/Ossec/etc/client.keys``                 |
+------------------------+----------------------------------------------------+
| Wazuh agent on Windows | ``C:\Program Files (x86)\ossec-agent\client.keys`` |
+------------------------+----------------------------------------------------+

The manager package installs ``/etc/wazuh-manager/client.keys`` owned by the ``wazuh-manager`` user and group, with mode ``0660``.

File format
-----------

Each line has four fields separated by single spaces:

.. code-block:: none

   <ID> <NAME> <ADDRESS> <KEY>

**ID** is the agent identifier.

+------------+------------------------------------------------------------+
| Property   | Value                                                      |
+============+============================================================+
| Characters | Digits only                                                |
+------------+------------------------------------------------------------+
| Length     | Up to 8 digits                                             |
+------------+------------------------------------------------------------+
| Padding    | Zero-padded to at least three digits, for example ``001``, |
|            | ``042``, and ``1234``                                      |
+------------+------------------------------------------------------------+
| Range      | ``1`` to ``99999999``. ID ``0`` is refused for an agent.   |
+------------+------------------------------------------------------------+
| Unique     | Yes                                                        |
+------------+------------------------------------------------------------+

``wazuh-manager-authd`` gives each new agent the ID after the highest one it has handed out. It records the highest ID it has handed out in ``/var/wazuh-manager/queue/authd/pending-purges``, so each ID is assigned once. An explicit ID sent to ``POST /agents/insert`` is rewritten to its canonical form, so ``0042`` becomes ``042``. That ID also raises the highest ID, and deleting the agent does not lower it. Once ID 99999999 is taken, enrollment fails with Agent limit (0) reached. To lower the value, edit ``pending-purges`` while the Wazuh manager is stopped.

**NAME** is the agent name. The rule depends on how the agent enrolls:

-  Port 1515 enrollment applies the strict rule: 2 to 128 characters, made of letters, digits, ``-``, ``_``, and ``.``, not starting with ``.``.
-  The Wazuh manager API accepts 1 to 128 characters: ASCII letters, digits, ``_``, ``-``, ``.``, and ``%``.
-  The HTTPS ``POST /enroll`` route applies its own validator before it reaches ``wazuh-manager-authd``.

Names are unique.

**ADDRESS** is the source address the agent is allowed to connect from.

+-------------+----------------------------------------------------------------+
| Property    | Value                                                          |
+=============+================================================================+
| Format      | ``any``, a single IPv4 or IPv6 address, or a network in CIDR   |
|             | notation                                                       |
+-------------+----------------------------------------------------------------+
| Enforcement | The HTTPS channel and the legacy channel both reject a request |
|             | whose source address does not match                            |
+-------------+----------------------------------------------------------------+

The address is checked against the TCP peer. The bearer token carries no address, so NAT between the agent and the manager keeps working.

**KEY** is the pre-shared secret.

+--------------------------+----------------------------------------------------------------+
| Property                 | Value                                                          |
+==========================+================================================================+
| Format                   | 64 lowercase hexadecimal characters, the hex form of 32 random |
|                          | bytes                                                          |
+--------------------------+----------------------------------------------------------------+
| Generator                | ``wazuh-manager-authd``, from the OpenSSL CSPRNG               |
+--------------------------+----------------------------------------------------------------+
| Use on the HTTPS channel | The 32 decoded bytes are the HMAC-SHA256 key of the agent's    |
|                          | JWT                                                            |
+--------------------------+----------------------------------------------------------------+

On the HTTPS channel, a key of any other shape gets ``401`` with the failure class ``invalid_signature``, and the manager logs a warning that names the line. Re-enroll the agent to give it a valid key.

Removed and ignored entries
---------------------------

Every reader of the file skips these lines:

-  A line that starts with ``#`` or with a space.
-  An entry whose name starts with ``#`` or ``!``.

When an agent is deleted, ``wazuh-manager-authd`` keeps its line as ``<ID> !<NAME> <ADDRESS> <KEY>``, unless one of these applies:

-  ``<auth><purge>`` is ``yes``.
-  The deletion asked for a purge, as in ``DELETE /agents?purge=true``.

The code default of ``<purge>`` is ``no``. The ``wazuh-manager.conf`` that the installer writes sets ``<purge>yes</purge>``, so an installed manager drops the line of a deleted agent.

Edit ``/etc/wazuh-manager/client.keys`` by hand only while the Wazuh manager is stopped. ``wazuh-manager-authd`` rewrites the whole file from its in-memory keystore.

How the manager maintains the file
----------------------------------

``wazuh-manager-authd`` owns the keystore. Enrollments from port 1515, from the HTTPS ``POST /enroll`` route, and from the Wazuh manager API all reach the same in-memory keystore.

#. ``wazuh-manager-authd`` validates the request, assigns the ID, and generates the key in memory.
#. The answer goes back to the agent with its ID and key.
#. The writer thread rewrites ``/etc/wazuh-manager/client.keys`` as a whole, through a temporary file and an atomic rename.
#. ``wazuh-manager-remoted`` reloads the file and accepts the agent from then on.

Until ``wazuh-manager-remoted`` reloads the file, it does not know the agent's new key, and the agent's requests get ``401``. The writer thread runs only on the master node. A worker node forwards each enrollment to the master and receives ``client.keys`` through the cluster integrity synchronization, which runs every 9 seconds.

Other files that ``wazuh-manager-authd`` keeps next to the keystore:

+-------------------------------------------------------+----------------------------------------------------------------+
| Path                                                  | Contents                                                       |
+=======================================================+================================================================+
| ``/etc/wazuh-manager/authd.pass``                     | The shared enrollment password, when ``<use_password>`` is on. |
|                                                       | The master generates it at start if it is absent and           |
|                                                       | replicates it to the workers.                                  |
+-------------------------------------------------------+----------------------------------------------------------------+
| ``/etc/wazuh-manager/enrollment_tokens.json``         | The enrollment token store. Only the master mints, consumes,   |
|                                                       | and revokes tokens.                                            |
+-------------------------------------------------------+----------------------------------------------------------------+
| ``/var/wazuh-manager/queue/authd/pending-purges``     | Deletions whose indexer purge is still owed, plus the highest  |
|                                                       | ID and sequence ever handed out. Normally empty of deletions.  |
+-------------------------------------------------------+----------------------------------------------------------------+
| ``/var/wazuh-manager/queue/authd/pending-identities`` | Credentials handed out but not yet committed to the agent      |
|                                                       | database. Mode ``0640``, stored in clear text. Normally empty. |
+-------------------------------------------------------+----------------------------------------------------------------+
| ``/var/wazuh-manager/queue/agents-timestamp``         | Registration time of each agent.                               |
+-------------------------------------------------------+----------------------------------------------------------------+
| ``/var/wazuh-manager/queue/rids/<AGENT_ID>``          | Anti-replay counters of a legacy agent, removed with the       |
|                                                       | agent.                                                         |
+-------------------------------------------------------+----------------------------------------------------------------+

On the agent, ``etc/reenroll.secret`` under the installation directory (on Windows, ``reenroll.secret`` directly in the installation folder) holds ``<AGENT_ID> <SECRET>``. The agent uses the secret to re-enroll under the same ID when the manager reports its key as unknown.

Example
-------

The last line is a removed agent: its name starts with ``!``.

.. code-block:: none

   001 web-server-01 any 8d6445a66362649f5d78cba535652dedd7ce579fee52fa3a5e578a1ae43e25b0
   002 db-server-01 10.0.1.2 b1e0ddb29279a612f9ded52b6e52a16229c193730bb6b88cd1a84149226fabf4
   003 app-server-01 10.1.2.0/24 21b90352564fc401b9aea7483689676e332e074c65d0b7aafaa813f5481ae0fd
   004 !old-host any 140c683afa1b8a0ea8d5d086c055393c20652c0c094781c4d03c5adf82e82ebe
