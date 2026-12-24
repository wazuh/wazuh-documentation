.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The event payload, agent channel, and internal batch formats that Wazuh uses to move events from agents to the engine.

.. _message-format:

Message formats
===============

Wazuh moves events in three formats:

-  **Event payload**: the ``<QUEUE>:<LOCATION>:<MESSAGE>`` string that every event carries, from the agent module that produced it to the engine.
-  **Agent channel**: how a Wazuh agent reaches the Wazuh manager. Wazuh agent 5.x uses an HTTPS API on port 1517. Wazuh agent 4.x uses the legacy encrypted channel on port 1514.
-  **Internal batch**: how ``wazuh-manager-remoted`` hands events to the engine, ``wazuh-manager-analysisd``, over a local Unix socket.

Input logs are the raw strings that the Wazuh agent collects: log file lines, Windows events, and command output. Logcollector sends each one as an event payload on queue ``1``. The engine decoders parse and normalize it to the Wazuh Common Schema on the manager.

Event payload
-------------

Every event is one string in this format:

.. code-block:: none

   <QUEUE>:<LOCATION>:<MESSAGE>

+----------------+--------------------------------------------------------------+
| Part           | Rule                                                         |
+================+==============================================================+
| ``<QUEUE>``    | Exactly one byte, from ``0x01`` to ``0x7F``, identifying the |
|                | source. The engine stores its numeric value, so ``1`` is     |
|                | stored as ``49``.                                            |
+----------------+--------------------------------------------------------------+
| ``:``          | The second byte of the payload.                              |
+----------------+--------------------------------------------------------------+
| ``<LOCATION>`` | Where the event came from, never empty. A ``:`` inside it is |
|                | escaped as ``|:``, so ``C:\app\service.log`` travels as      |
|                | ``C|:\app\service.log``.                                     |
+----------------+--------------------------------------------------------------+
| ``:``          | The first ``:`` not preceded by ``|`` ends the location.     |
+----------------+--------------------------------------------------------------+
| ``<MESSAGE>``  | The event itself, raw text or JSON. It can contain ``:``.    |
+----------------+--------------------------------------------------------------+

The queue identifiers are defined in ``src/shared/include/mq_op.h``:

+-------+------------------------------------------------------------+
| Queue | Source                                                     |
+=======+============================================================+
| ``1`` | Log collector: log files, command output, and integrations |
+-------+------------------------------------------------------------+
| ``3`` | Host information                                           |
+-------+------------------------------------------------------------+
| ``4`` | Secure messages                                            |
+-------+------------------------------------------------------------+
| ``8`` | File integrity monitoring                                  |
+-------+------------------------------------------------------------+
| ``9`` | Rootcheck                                                  |
+-------+------------------------------------------------------------+
| ``d`` | Syscollector                                               |
+-------+------------------------------------------------------------+
| ``f`` | Windows event channel                                      |
+-------+------------------------------------------------------------+
| ``p`` | Security configuration assessment                          |
+-------+------------------------------------------------------------+
| ``u`` | Agent upgrade                                              |
+-------+------------------------------------------------------------+

Example of an event payload:

.. code-block:: none

   1:/var/log/auth.log:Jan  5 10:00:01 web-server-01 sshd[1234]: Accepted publickey for admin from 192.168.1.100 port 54321 ssh2

The engine accepts a batch after checking its framing, and parses each payload afterwards. It drops a payload that breaks one of the rules above, counts it in the ``router.events.malformed`` metric, and logs ``Dropped a malformed event: <REASON>``. The log message is throttled, and the metric counts every drop.

Agent channel
-------------

+--------------+-------------------------------------------+-----------------------------------------------+
| Port         | Listener                                  | Serves                                        |
+==============+===========================================+===============================================+
| ``1517/tcp`` | ``wazuh-manager-remoted`` HTTPS agent API | Wazuh agent 5.x, enrollment included. Always  |
|              |                                           | enabled.                                      |
+--------------+-------------------------------------------+-----------------------------------------------+
| ``1514``     | ``wazuh-manager-remoted`` legacy listener | Wazuh agent 4.x, when ``<remote><legacy>`` is |
|              |                                           | enabled. The installer enables it.            |
+--------------+-------------------------------------------+-----------------------------------------------+
| ``1515/tcp`` | ``wazuh-manager-authd`` TLS enrollment    | Wazuh agent 4.x. Follows ``<remote><legacy>`` |
|              |                                           | unless ``<auth><legacy_enrollment>`` is set.  |
+--------------+-------------------------------------------+-----------------------------------------------+

HTTPS channel
^^^^^^^^^^^^^

Wazuh agent 5.x sends one HTTPS request per operation. Every route is served under ``<remote><https><global_prefix>``, which is ``/wazuh-manager/`` by default. For example, the agent sends events to ``POST /wazuh-manager/stateless``.

+---------------------+------------------------------------------------+-----------------------+
| Route               | Purpose                                        | Authentication        |
+=====================+================================================+=======================+
| ``GET /``           | Liveness probe. Answers                        | None                  |
|                     | ``{"status":"ok","module":"remoted"}``.        |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``GET /cacerts``    | Distributes the CA that signs the listener     | None                  |
|                     | certificate.                                   |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /enroll``    | Enrollment. ``wazuh-manager-remoted`` forwards | Enrollment credential |
|                     | it to ``wazuh-manager-authd`` over its local   |                       |
|                     | socket.                                        |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /control``   | Agent lifecycle: ``startup``, ``notify`` every | Agent JWT             |
|                     | 10 seconds, and ``shutdown``. The ``notify``   |                       |
|                     | answer carries pending tasks, such as active   |                       |
|                     | response.                                      |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /stateless`` | Event ingestion, as a batch of event payloads. | Agent JWT             |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /stateful``  | Inventory synchronization, one whole session   | Agent JWT             |
|                     | per request.                                   |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /download``  | Centralized configuration (``merged.mg``) or a | Agent JWT             |
|                     | WPK upgrade package, streamed.                 |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /scan/vd``   | Vulnerability rescan, requested when a         | Agent JWT             |
|                     | ``notify`` answer reports a newer feed.        |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /stats``     | Agent statistics, indexed into                 | Agent JWT             |
|                     | ``wazuh-agent-stats``. Off by default.         |                       |
+---------------------+------------------------------------------------+-----------------------+
| ``POST /config``    | Agent configuration report, indexed into       | Agent JWT             |
|                     | ``wazuh-agent-config``.                        |                       |
+---------------------+------------------------------------------------+-----------------------+

Every authenticated request carries two headers:

.. code-block:: none

   protocol-version: 1
   Authorization: Bearer <HEADER>.<CLAIMS>.<SIGNATURE>

The bearer is a JWT of the closed profile ``wazuh-agent+jwt``:

+-----------+-----------------------------------------------------------------+
| Part      | Value                                                           |
+===========+=================================================================+
| Header    | Exactly                                                         |
|           | ``{"alg":"HS256","kid":"<AGENT_ID>","typ":"wazuh-agent+jwt"}``, |
|           | with ``kid`` zero-padded                                        |
+-----------+-----------------------------------------------------------------+
| Claims    | Exactly ``exp``, ``iat``, ``iss``                               |
|           | (``wazuh-agent/<AGENT_ID>``), ``jti``, ``nbf`` (equal to        |
|           | ``iat``), and ``sub`` (``<AGENT_ID>``)                          |
+-----------+-----------------------------------------------------------------+
| Lifetime  | 60 seconds, accepted with 30 seconds of clock skew              |
|           | (``remoted.jwt_max_age`` and ``remoted.jwt_clock_skew``)        |
+-----------+-----------------------------------------------------------------+
| ``jti``   | 16 random bytes, base64url, fresh for each request              |
+-----------+-----------------------------------------------------------------+
| Signature | HMAC-SHA256 with the 32 bytes decoded from the agent's          |
|           | ``client.keys`` key                                             |
+-----------+-----------------------------------------------------------------+
| Size      | At most 4096 bytes                                              |
+-----------+-----------------------------------------------------------------+

The key itself never travels. Keep the clocks of the agents and the manager synchronized: a skewed agent clock gets ``401 Invalid client authentication``. The token covers identity and freshness, and TLS protects the method, the path, and the body.

``POST /stateless`` carries a batch: one header line, then one line per event.

.. code-block:: none

   H {"wazuh":{"agent":{"id":"001","name":"web-server-01","version":"v5.0.0","groups":["default"],"host":{"architecture":"x86_64","hostname":"web-server-01","os":{"name":"Ubuntu","version":"24.04","platform":"ubuntu","type":"linux"}}}}}
   E 1:/var/log/auth.log:Jan  5 10:00:00 web-server-01 sshd[1234]: Connection from 192.168.1.100 port 54321 on 10.0.0.5 port 22
   E 1:/var/log/auth.log:Jan  5 10:00:01 web-server-01 sshd[1234]: Accepted publickey for admin from 192.168.1.100 port 54321 ssh2

Rules for the batch on this route:

-  The agent writes the ``H`` line. ``wazuh.agent.id`` must be a JSON string equal to the authenticated agent ID, as in ``"001"``. Any other value gets ``400 Invalid event batch``.
-  The ``H`` line JSON is at most 8 KiB.
-  An event that spans several lines indents each continuation line with one space. The receiver strips exactly one leading space.
-  The agent sends no ``Content-Type`` on this route. The body can be compressed with ``Content-Encoding: zstd``. ``wazuh-manager-remoted`` decompresses it only after authentication, up to ``remoted.auth_max_decoded_body_size``, 32 MiB by default. Any other encoding gets ``415``, and so does zstd when ``remoted.http_content_encoding_enabled`` is ``0``. A body that is not a valid zstd frame gets ``400 Malformed compressed body``.
-  The whole body is bounded by ``<remote><https><max_body_size>`` in ``/etc/wazuh-manager/wazuh-manager.conf``, 10 MiB by default, and by ``remoted.auth_max_body_size``, 5 MiB by default. A body over ``remoted.auth_max_body_size`` gets 413 Payload Too Large. If ``<max_body_size>`` is lower than ``remoted.auth_max_body_size``, a request between the two is closed with no answer. Set ``remoted.*`` options in ``/etc/wazuh-manager/wazuh-manager-internal-options.conf``.

``wazuh-manager-remoted`` answers ``202 Accepted`` once the engine has queued the batch.

Legacy channel
^^^^^^^^^^^^^^

The legacy listener keeps the 4.x secure message format for Wazuh agent 4.x. The implementation is in ``src/shared/os_crypto/shared/msgs.c``.

+---------------+----------------------------------------------------------------+
| Element       | Format                                                         |
+===============+================================================================+
| Agent prefix  | ``!<AGENT_ID>!`` in front of the message when the agent's      |
|               | ``client.keys`` address is not a single host                   |
+---------------+----------------------------------------------------------------+
| Cipher marker | ``#AES:`` for AES, or ``:`` for Blowfish. The manager answers  |
|               | with the cipher the agent used.                                |
+---------------+----------------------------------------------------------------+
| Plain block   | MD5 checksum, a random number, the global and local counters,  |
|               | then the event                                                 |
+---------------+----------------------------------------------------------------+
| Encoding      | zlib compression, padding with ``!`` to a multiple of 8 bytes, |
|               | then encryption with the agent's key                           |
+---------------+----------------------------------------------------------------+
| TCP framing   | A 4-byte length prefix before each message. UDP sends the      |
|               | message as one datagram.                                       |
+---------------+----------------------------------------------------------------+

The legacy channel carries events, keep-alives, centralized configuration, and remote upgrades of 4.x agents. Retire it once the fleet runs Wazuh agent 5.x: remove the ``<remote><legacy>`` block from ``/etc/wazuh-manager/wazuh-manager.conf``, then close ports 1514 and 1515.

Internal batch from remoted to the engine
-----------------------------------------

The batch from ``wazuh-manager-remoted`` to the engine is internal to the Wazuh manager. The vulnerability scanner of ``wazuh-manager-modulesd`` posts to the same socket.

+--------------+---------------------------------------------------------------+
| Property     | Value                                                         |
+==============+===============================================================+
| Socket       | ``/var/wazuh-manager/queue/sockets/engine-ingest-http.sock``, |
|              | mode ``0660``                                                 |
+--------------+---------------------------------------------------------------+
| Request      | ``POST /events/enriched``                                     |
+--------------+---------------------------------------------------------------+
| Content type | ``application/x-ndjson`` from the HTTPS channel,              |
|              | ``application/x-wev1`` from the legacy dispatcher             |
+--------------+---------------------------------------------------------------+
| User agent   | ``wazuh-manager-remoted/1.0``                                 |
+--------------+---------------------------------------------------------------+

Both content types carry the same ``H`` and ``E`` format. On the HTTPS channel, ``wazuh-manager-remoted`` forwards the agent's body byte for byte. On the legacy channel, it writes the ``H`` line from the agent metadata and adds one ``E`` line per decrypted 4.x message.

The ``H`` line is compact JSON with every field under ``wazuh``. Only ``wazuh.agent.id`` is required.

+------------------------------------------------------------+------------------------------------------------------+
| Field                                                      | Example                                              |
+============================================================+======================================================+
| ``wazuh.agent.id``                                         | ``"001"``                                            |
+------------------------------------------------------------+------------------------------------------------------+
| ``wazuh.agent.name``                                       | ``"web-server-01"``                                  |
+------------------------------------------------------------+------------------------------------------------------+
| ``wazuh.agent.version``                                    | ``"v5.0.0"``, or the 4.x keep-alive text such as     |
|                                                            | ``"Wazuh v4.14.3"`` on the legacy channel            |
+------------------------------------------------------------+------------------------------------------------------+
| ``wazuh.agent.groups``                                     | ``["default"]``                                      |
+------------------------------------------------------------+------------------------------------------------------+
| ``wazuh.agent.host.architecture``                          | ``"x86_64"``                                         |
+------------------------------------------------------------+------------------------------------------------------+
| ``wazuh.agent.host.hostname``                              | ``"web-server-01"``                                  |
+------------------------------------------------------------+------------------------------------------------------+
| ``wazuh.agent.host.os.name``, ``.version``, ``.platform``, | ``"Ubuntu"``, ``"24.04"``, ``"ubuntu"``, ``"linux"`` |
| ``.type``                                                  |                                                      |
+------------------------------------------------------------+------------------------------------------------------+
| ``wazuh.cluster.name``, ``wazuh.cluster.node``             | ``"wazuh"``, ``"master-node"``                       |
+------------------------------------------------------------+------------------------------------------------------+

The engine answers:

-  ``200``: the header and the framing parsed, and the events are queued.
-  ``400``: the batch did not parse, and nothing of it is ingested. The engine logs ``[API::Event] Failed to parse request: '<MESSAGE>'``.
-  ``500``: an internal engine error.
