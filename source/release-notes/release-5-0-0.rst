.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Wazuh 5.0.0 has been released. Check out our release notes to discover the changes and additions of this release.

5.0.0 Release notes - 15 December 2026
======================================

This section lists the changes in version 5.0.0. Every update of the Wazuh solution is cumulative and includes all enhancements and fixes from previous releases.

Wazuh 5.0.0 is a major release that changes the architecture of the Wazuh platform. It adopts the Wazuh Common Schema (WCS) across the platform, replaces ``analysisd`` with a new normalization engine, moves detection to the Wazuh indexer, and delivers threat intelligence and security content independently of platform upgrades. The Wazuh manager now sends data straight to the Wazuh indexer, and the Wazuh indexer and Wazuh dashboard move to OpenSearch 3.

If you are moving from Wazuh 4.x, read `Breaking changes`_ before you start, then follow the :doc:`Migration guide </migration-guide/index>`.

Highlights
----------

-  **Wazuh Common Schema enforcement**: WCS becomes the foundational schema across the platform, standardizing security-focused field conventions for normalization, detection, search, and visualization.
-  **New normalization engine**: The new engine replaces ``analysisd`` as the event normalization backbone, introducing WCS-aligned YAML decoders, native IoC enrichment, GeoIP lookups, advanced filtering, and content lifecycle management.
-  **Indexer-based detection through Security Analytics**: Detection logic has moved to the Wazuh indexer, where WCS-normalized events are evaluated using a modified Sigma-like rule syntax.
-  **Detection content migration**: Rules and detectors have been adapted to the new Security Analytics model, aligning detection content with the new normalization and indexing architecture.
-  **Decoupled CTI and content updates**: CTI and security content updates are no longer tied to core platform upgrades, enabling faster and more flexible delivery of CVEs, IoCs, decoders, rules, detectors, and related artifacts.
-  **Cloud-based CTI and content distribution**: Wazuh Cloud is used as the source for continuous CTI and content delivery, supporting a more centralized and updatable security content model.
-  **State data synchronization redesign**: Synchronization for FIM, SCA, IT Hygiene, and Vulnerability Detection has been streamlined, reducing reliance on middleware databases and simplifying the synchronization model.
-  **Additional synchronization improvements**: Further improvements have been introduced to support the new state synchronization architecture and reduce operational complexity.
-  **Optimized Manager-to-Indexer data flow**: The Wazuh manager now connects directly to the Wazuh indexer, removing the need for Filebeat and simplifying the event ingestion pipeline.
-  **Agent and Manager separation**: The separation between agent and manager components has been reinforced, improving architectural clarity, maintainability, and deployment consistency.
-  **Remote agent upgrade support**: Remote upgrades to Wazuh agent 5.0.0 are supported. Wazuh 4.14.x agents remain compatible with Wazuh 5.x managers with limited capabilities, preserving operational continuity during migration.
-  **Wazuh indexer upgrade to OpenSearch 3.x**: The Wazuh indexer has been upgraded from OpenSearch 2.x to OpenSearch 3.x, improving performance, security, and compatibility with the new indexer generation.
-  **Wazuh dashboard upgrade to OpenSearch 3.x**: The Wazuh dashboard has also been upgraded to OpenSearch 3.x, ensuring compatibility with the upgraded indexer and supporting the broader platform modernization effort.
-  **HTTPS agent–manager communication**: Agents can now connect to the manager over HTTPS through a new HTTPS server component in ``wazuh-manager-remoted``, improving load balancing and alignment with industry standards while maintaining compatibility with existing 4.x agent connections.

Breaking changes
----------------

Review these changes before moving a Wazuh 4.x deployment to 5.0. The Wazuh indexer, Wazuh manager, and Wazuh dashboard of a Wazuh 4.x deployment aren't upgraded in place: you install Wazuh 5.0 as a new deployment and move your data to it. To move the deployment, see the :doc:`Migration guide </migration-guide/index>`.

-  **New installation paths**: The Wazuh manager is installed in ``/var/wazuh-manager`` instead of ``/var/ossec``, and its configuration is in ``/etc/wazuh-manager``. Update any scripts, integrations, or tools that use the old paths.
-  **No agent 000**: The Wazuh manager no longer monitors its own host as agent ``000``. To keep monitoring that host, install a Wazuh agent on it.
-  **Filebeat removed**: The Wazuh manager sends alerts and events to the Wazuh indexer through its own indexer connector. Remove Filebeat and any Filebeat-based customizations, such as custom pipelines or index templates.
-  **OpenSearch 3**: The Wazuh indexer and Wazuh dashboard are based on OpenSearch 3. Check custom plugins, index templates, ingest pipelines, and dashboard objects for compatibility.
-  **New ruleset and detection**: The new normalization engine and Security Analytics replace the 4.x decoders and rules. Custom 4.x decoders and rules are not loaded and must be rewritten for the new format.
-  **Cluster by default**: Every Wazuh manager runs as a cluster node. The ``cluster.disabled`` option has been removed.
-  **Stricter configuration**: The Wazuh manager doesn't start if its configuration contains removed options or modules, such as CIS-CAT, OpenSCAP, and Osquery. Wazuh agents ignore them and log an informational message. Remove them from any Wazuh 4.x configuration that you copy to a Wazuh 5.0 manager.
-  **Removed platforms**: Wazuh 5.0 agents no longer support HP-UX, Solaris, AIX, CentOS 5, RHEL 5 derivatives, SLES 11, Windows XP, Windows Vista, or Windows Server 2003.

What's new
----------

This release includes new features or enhancements as the following:

Wazuh manager
^^^^^^^^^^^^^

-  `#37702 <https://github.com/wazuh/wazuh/issues/37702>`__ Added HTTPS communication between Wazuh agents and the manager: a new HTTPS transport, protocol, and control plane (connection, configuration, statistics, task dispatch, remote upgrade, and event ingestion) replacing the legacy MQ/DGRAM-based agent-manager protocol end to end.
-  `#29585 <https://github.com/wazuh/wazuh/issues/29585>`__ `#35244 <https://github.com/wazuh/wazuh/pull/35244>`__ Added the Wazuh Engine as ``wazuh-manager-analysisd``, replacing the 4.x ``analysisd`` end to end: event ingestion from ``remoted`` and the other manager modules, a new ruleset with decoders, event filters and IOC and GeoIP enrichment, configuration validation and the metrics served through ``GET /cluster/{node_id}/daemons/stats``. It can also run as a standalone binary.

   .. Corrected from the upstream changelog: #35244 removed the alerts.json/archives.json output before 5.0.0-rc1, so the entry no longer lists it.

-  `#30292 <https://github.com/wazuh/wazuh/issues/30292>`__ Added the server-side Inventory Sync module in ``wazuh-manager-modulesd``, which receives the agents' stateful inventory sessions (FIM, System Inventory, SCA) over HTTPS and propagates them to the Wazuh Indexer transactionally, replacing the legacy ``rsync``/``wazuh-db`` synchronization path.
-  `#31295 <https://github.com/wazuh/wazuh/issues/31295>`__ Added cluster-by-default deployment model: all Wazuh manager installations now run as a cluster node, removing the distinction between clustered and non-clustered deployments. The ``cluster.disabled`` configuration option has been removed.
-  `#35623 <https://github.com/wazuh/wazuh/issues/35623>`__ Added CVSS v4.0 support to the Vulnerability Scanner.
-  `#36000 <https://github.com/wazuh/wazuh/issues/36000>`__ Added new CVE 5.0 schema fields to the Vulnerability Detector content model.
-  `#35579 <https://github.com/wazuh/wazuh/issues/35579>`__ Added manager watermarks.
-  `#37706 <https://github.com/wazuh/wazuh/issues/37706>`__ `#1927 <https://github.com/wazuh/wazuh-indexer/issues/1927>`__ Added default API role mappings for the user names ``wazuh-admin``, ``wazuh-readonly`` and ``wazuh-demo``.

   .. Corrected from the upstream changelog: wazuh/wazuh-indexer#1922 and #1938 (for wazuh/wazuh-indexer#1927) removed these users from the indexer before 5.0.0-rc1, so the entry no longer calls them indexer users.

-  `#38157 <https://github.com/wazuh/wazuh/issues/38157>`__ Added installation-time variables to customize the default ``<remote>`` configuration on source, DEB, and RPM manager installations.
-  `#38553 <https://github.com/wazuh/wazuh/issues/38553>`__ Added the ``PUT /agents/scan/vulnerability`` endpoint to trigger an on-demand vulnerability scan for one agent, a list of agents, or all agents.
-  `#38589 <https://github.com/wazuh/wazuh/issues/38589>`__ Added recurring manager tasks to the Task Manager: the agent disconnection sweep, the deletion of long-disconnected agents, and manager log rotation now run as durable, retried tasks inside ``wazuh-manager-modulesd``. Their resolved settings are reported by ``GET /manager/configuration/wmodules/wmodules``.
-  `#38862 <https://github.com/wazuh/wazuh/issues/38862>`__ Added a warning logged by ``wazuh-manager-apid`` on every start for each API default user (``wazuh``, ``wazuh-internal-client``) whose password is still the one shipped with the package, pointing at ``/var/wazuh-manager/bin/rbac_control change-password``. The API starts either way.
-  `#38993 <https://github.com/wazuh/wazuh/issues/38993>`__ Added enrollment tokens: an operator mints a token on the master (``wazuh-manager-authd --create-enrollment-token --address <host>``, or ``POST /agents/enrollment-tokens`` with the new RBAC actions ``enrollment_token:create/read/delete``) that names the manager, pins its CA and carries a one-time-issued credential; a new agent pastes it and enrolls over ``POST /enroll`` on port 1517 with a ``wazuh-enroll+jwt`` bearer whose ``kid`` is the token id, without the shared enrollment password. Tokens have a TTL, an optional use cap and a description, are listed and revoked from the CLI or the API (``GET``/``DELETE /agents/enrollment-tokens``), live in ``/etc/wazuh-manager/enrollment_tokens.json`` (written by the master only, replicated to the workers by the cluster like ``client.keys``), and are refused with ``9022``/``9023``/``9024`` (``403`` on ``/enroll``) when unknown or revoked, expired, or out of uses — a revoked token may equally be refused earlier, as ``remoted``'s uniform ``401``, when its own replica already knows: both answers are correct and which one an agent sees depends on who notices first.
-  `#38993 <https://github.com/wazuh/wazuh/issues/38993>`__ Added a per-agent re-enrollment secret: every enrollment answers a fifth field, ``reenroll_secret`` (64 hex chars, stored in ``global.db`` only, never in ``client.keys``), and an agent that presents a ``wazuh-enroll+jwt`` bearer whose ``kid`` is its own id, signed with the key derived from that secret, keeps its id and receives a fresh key and a fresh secret — no deletion, no indexer purge (``global set-agent-credentials``). The master verifies the bearer (``9026``/``9027``/``9028``) with the same clock window as ``remoted`` (``remoted.jwt_max_age``/``remoted.jwt_clock_skew``). There is no upgrade path for a ``global.db`` created before the column: that database is recreated, and rebuilding its agent rows from ``client.keys`` does not restore the secrets — ``client.keys`` never held them — so those agents must enroll again.
-  `#38994 <https://github.com/wazuh/wazuh/issues/38994>`__ Added the RBAC action ``cluster:read_secrets``, now the only thing that returns the enrollment password and the cluster key in clear through ``GET /cluster/local/config`` and the two node configuration endpoints. Until now any caller allowed to *write* the configuration (``cluster:update_config``) could read those values as a side effect, and the disclosure left no record: it is now granted by the new default policy ``secrets_read``, held only by ``administrator``, and checked against the node that answers -- a grant over one node does not uncover another's -- and every disclosure is logged as ``secret_read`` with the user and the fields, never the value, in ``api.log`` for the local read and in the answering node's ``cluster.log`` for the forwarded ones. ``cluster_admin`` and ``wazuh_indexer_admin`` no longer see them in clear, and an ``rbac.db`` created before this change does not receive the new policy, so its ``administrator`` sees the values masked until the database is recreated or the policy is added. The masking also fails closed: a failure while masking now fails the request instead of returning the unmasked payload.
-  `#38994 <https://github.com/wazuh/wazuh/issues/38994>`__ Added ``wazuh-manager-authd --purge-enrollment-tokens [--all] [--force]`` and ``DELETE /agents/enrollment-tokens?status=dead|all`` to remove enrollment tokens from the store, which until now only ever grew: revoking marks a token and leaves it listed, purging removes it. The default scope takes only the tokens that can no longer authorise an enrollment (revoked, expired or out of uses) and never one that is merely unused. The store is now bounded at 5000 tokens and 7 MiB of file, whichever binds first, one MiB under the size above which the managers' read-only replica stops accepting it; a mint that finds the store full purges the dead entries by itself and is only refused (``9025``) when that many tokens are genuinely in use.
-  `#39109 <https://github.com/wazuh/wazuh/issues/39109>`__ Added ``tools/migration/wazuh-migrate-identity.py``, which carries a 4.x manager's agents, groups, group configuration, enrollment password and API users into a fresh 5.0 installation. It reads the identity out of the stopped 4.x manager's files and recreates it on the 5.0 manager through the manager's own API, so the manager validates every agent and group and writes ``client.keys`` and the registry itself, then compares the result against what it carried. The connection to the API is always verified: a loopback ``--api-url`` is checked against the target's own ``/etc/wazuh-manager/certs/root-ca.pem``, any other address requires ``--api-ca``, and plain ``http://`` is accepted only on loopback.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Added a credential resolution ladder, run from ``postinst``/``%post``/``install.sh`` at installation and again from ``wazuh-manager-control start``, which is what the systemd unit runs. For each credential it takes, in order, what is already in the manager's own store, then a key set in the environment or in ``/etc/wazuh-manager/local.env`` (the environment wins), then -- only for what the manager owns -- a generated value, published in ``/etc/wazuh-manager/export/credentials.env`` (``root:root 0600``) for the dashboard on the same host. It owns ``WAZUH_MANAGER_API_PASSWORD`` and ``WAZUH_MANAGER_WUI_PASSWORD``, seeded into ``rbac.db`` through stdin and never argv; it only consumes ``WAZUH_INDEXER_MANAGER_PASSWORD``, which it also takes from the indexer's ``/etc/wazuh-indexer/export/credentials.env`` on the same host, stores in its keystore, and never generates or publishes. The installer always exits ``0`` and checks nothing, because the answer changes between the two moments and only the answer at start matters. An unresolved or invalid credential leaves the unit ``failed`` with every missing key named in the journal, and no value is ever printed.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Added TLS certificate issuance to that ladder, at installation **only**: neither a service start nor a package upgrade re-examines, re-anchors or reissues a pair, because issuing one is a signature rather than a lookup. A pair replaced out of band therefore survives both untouched. What ``/etc/wazuh-manager/ca/`` holds -- not a mode flag -- selects between minting the manager's own CA (only when nothing else is there), issuing from a CA staged with its key, keeping a pre-issued pair, and issuing nothing when the staged CA carries no private key, so a host never given a CA key cannot sign. The agent listener's pair (``certs/remoted.pem``) and the Server API's (``certs/apid.pem``) each get their own subject alternative names, from ``WAZUH_MANAGER_REMOTED_CERT_SANS`` and ``WAZUH_MANAGER_APID_CERT_SANS``; when unset, the node name, its canonical name and the global-scope addresses of the default-route interfaces, plus loopback. A manager left without certificates is still caught before any daemon runs, by the configuration validator's ``(1244)`` verdict naming the file.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Added the tooling the ladder needs: ``/var/wazuh-manager/bin/rbac_control seed``, ``wazuh-manager-keystore -g`` (prints a stored value and exits non-zero when the key is unset), ``/var/wazuh-manager/bin/wazuh-manager-resolve-credentials --clear`` (removes what the resolver made and keeps what it was given, refused while a daemon runs, for an image whose ``postinst`` baked credentials into a layer every container would share), and ``USER_RESOLVE_CREDENTIALS`` in ``install.sh``, set to ``n`` by both packaging recipes because they stage a tree they copy into the package.
-  `#35905 <https://github.com/wazuh/wazuh/issues/35905>`__ Added caller module context to indexer-connector logs.
-  `#39923 <https://github.com/wazuh/wazuh/issues/39923>`__ Renamed the Server API default user ``wazuh-wui`` (ID ``2``), the account the Wazuh dashboard backend authenticates with, to ``wazuh-internal-client``, so it is no longer taken for a dashboard login. ``WAZUH_MANAGER_WUI_PASSWORD`` keeps its name.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Changed the Server API default users so they no longer ship with a password: ``users.yaml`` carries none, and ``wazuh`` and ``wazuh-internal-client`` are seeded with the value supplied to the credential resolver or, failing that, with a freshly generated 32-character password per installation -- so two clean installations never share a credential, and a deployment that bypasses the resolver is still unique. An already-seeded ``rbac.db`` is never reseeded, so upgrades change no credential; ``rbac_control factory-reset`` now regenerates rather than restoring ``wazuh``/``wazuh``. The start-up warning added in #38862 goes with the defaults it detected.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Changed the manager to be installed neither enabled nor started, by the packages and by ``install.sh`` alike -- ``systemctl enable --now wazuh-manager`` is the documented step, because the manager needs credentials it cannot always resolve at install time and a unit enabled without being started only produces a failed unit at the next reboot. The install-time certificate ``NOTICE`` is gone with it, replaced by the resolver's own verdict at the moment it either issues the pair or reports that it could not. ``wazuh-manager-remoted`` and ``wazuh-manager-authd`` no longer end their TLS preflight errors with "wazuh-manager does not generate TLS certificates": the hint now points at ownership and mode, which is what that error almost always means. Removal follows the package manager for ``/etc/wazuh-manager``, credentials included: a DEB ``remove`` and an RPM erase keep it, every file saved as ``*.save``, and a DEB ``purge`` removes it with the service account.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Changed ``wazuh-manager-apid`` to refuse to start when ``/var/wazuh-manager/api/configuration/security/rbac.db`` is absent or empty, instead of creating it. Creating it there seeded the two default users with generated passwords published nowhere -- not to ``/etc/wazuh-manager/export/credentials.env``, not to the log -- so the API came up and nobody could authenticate against it, with no record of the credential on the host. The database is the credential resolver's to create, through ``rbac_control seed``, and ``wazuh-manager-control start`` resolves credentials before any daemon runs; error ``2012`` now names that step. ``rbac_control factory-reset`` still recreates it.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Changed the Server API password rule to PCI DSS v4.0 requirement 8.3.6: 12 to 64 characters with at least one letter and one digit, from any printable ASCII except the space, no longer requiring both cases and a symbol -- it has to accept what rotation tools and other clients send. A value **supplied to the credential resolver** (the environment or ``/etc/wazuh-manager/local.env``) is held to a stricter rule: the same 12 to 64 length, drawn only from ``A-Z a-z 0-9 . , _ + : @ % ^ = ~ -``, with a lowercase letter, an uppercase letter, a digit and a symbol. That set is a subset of the API's and every class it requires satisfies the API's, so a value accepted at installation is never one the Server API rejects at rotation. Generated passwords meet both by construction.
-  `#38842 <https://github.com/wazuh/wazuh/issues/38842>`__ Changed the RBAC action required by ``GET /agents/{agent_id}/key`` from ``agent:read`` to the new ``agent:read_secrets`` action, so a role that can list agents no longer exports the pre-shared key needed to impersonate them. The new action applies to an ``rbac.db`` seeded from the defaults — a fresh installation or a ``rbac_control factory-reset``; a database preserved across a package upgrade keeps the policies it already had, and on such a box the endpoint is denied for every role until the database is reseeded. The action lives in the ``secrets_read`` default policy next to ``cluster:read_secrets``, so on a seeded database ``administrator`` is the only built-in role that can export an agent's key: ``agents_admin`` and ``wazuh_indexer_admin`` keep every other agent operation through ``agents_all`` but lose key export, as do ``readonly`` and ``agents_readonly``. Provisioning does not change: ``POST /agents`` still returns the key of the agent it creates under ``agent:create``, and minting an enrollment token is unchanged, so only re-reading an existing agent's key needs ``administrator``. Every key read is now recorded as a ``secret_read`` audit line naming the caller and the agents served. Custom policies that grant ``agent:read`` must add ``agent:read_secrets`` explicitly to retain key export.
-  `#38863 <https://github.com/wazuh/wazuh/issues/38863>`__ `#42140 <https://github.com/wazuh/wazuh/issues/42140>`__ Updated the bundled MITRE ATT&CK Enterprise dataset from v18.1 to v20.1 (new tactic TA0112 Defense Impairment, tactic TA0005 renamed to Stealth, 32 new and 17 revoked techniques). The database is generated at installation time; existing installations are not migrated.
-  `#38816 <https://github.com/wazuh/wazuh/issues/38816>`__ Replaced the manager's pseudo-XML configuration parser with a schema-validated strict-XML loader (``shared_modules/manager_config``): every consumer — the C daemons, the engine, the control script, the Python framework and the API — reads the same effective document; any daemon's ``-t`` and the new ``/var/wazuh-manager/bin/wazuh-manager-conf validate|get|dump`` CLI validate the whole file (including the installed schema copy ``/etc/wazuh-manager/wazuh-manager.schema.json``) with JSON-pointer diagnostics (error 1244); ``GET /cluster/{node_id}/configuration`` serves the canonical schema shape with native types, and ``cluster.key`` becomes mandatory. Constructs the old parser tolerated (multiple roots, raw ``&``, legacy comments, unknown options) are now rejected at startup — see the migration guide.
-  `#33377 <https://github.com/wazuh/wazuh/issues/33377>`__ `#33570 <https://github.com/wazuh/wazuh/issues/33570>`__ Upgraded embedded Python interpreter from 3.10 to 3.12.
-  `#30535 <https://github.com/wazuh/wazuh/issues/30535>`__ Adapted Vulnerability Detector input pipeline to the new Wazuh 5.0 synchronization algorithm, covering first-scan, inventory-change, and feed-update scenarios.
-  `#34608 <https://github.com/wazuh/wazuh/issues/34608>`__ Removed legacy configuration surfaces, database schemas, build targets, and compatibility layers in the second Wazuh manager cleanup phase.
-  `#35881 <https://github.com/wazuh/wazuh/issues/35881>`__ Reduced ``wazuh-manager`` Debian package dependencies, removing ``adduser``, ``lsb-release``, ``debconf``, and ``libc6``.
-  `#29734 <https://github.com/wazuh/wazuh/issues/29734>`__ Upgraded external dependencies: ``curl``, ``sqlite``, ``xz``, and ``libarchive``.
-  `#34479 <https://github.com/wazuh/wazuh/issues/34479>`__ Implemented cooperative-cancellation graceful termination for ``wmodules``.
-  `#35478 <https://github.com/wazuh/wazuh/issues/35478>`__ Preserved manager configuration files during package upgrades.
-  `#35479 <https://github.com/wazuh/wazuh/issues/35479>`__ Improved Wazuh manager directory layout.
-  `#35525 <https://github.com/wazuh/wazuh/issues/35525>`__ Updated manager index names to align with the new sync model.
-  `#36805 <https://github.com/wazuh/wazuh/issues/36805>`__ Randomized the cluster key generated during manager installation instead of using a hardcoded default.
-  `#36311 <https://github.com/wazuh/wazuh/issues/36311>`__ Changed the default Indexer user used by the Manager from ``admin`` to the restricted ``wazuh-server`` user, aligning with the Indexer RBAC least-privilege model.
-  `#36705 <https://github.com/wazuh/wazuh/issues/36705>`__ Enabled shared-password agent enrollment by default, persisting the auto-generated ``authd.pass`` and synchronizing it to worker nodes, with fail-closed password validation.
-  `#38091 <https://github.com/wazuh/wazuh/issues/38091>`__ Raised the minimum TLS protocol version accepted by ``wazuh-manager-authd`` (agent enrollment) to TLS 1.3, removed the ``ssl_auto_negotiate`` fallback and its ``-a`` CLI flag, and changed ``<auth><ciphers>`` to a TLS 1.3 ciphersuite list.
-  `#36453 <https://github.com/wazuh/wazuh/issues/36453>`__ Increased the minimum API user password length from 8 to 12 characters to align with PCI DSS.
-  `#38589 <https://github.com/wazuh/wazuh/issues/38589>`__ Renamed the manager's log rotation and agent monitoring internal options from ``monitord.*`` to ``wazuh_modules.manager_task_*``. An override left under an old name is silently ignored. Agents keep ``monitord.*`` for their own log rotation.
-  `#38436 <https://github.com/wazuh/wazuh/issues/38436>`__ Standardized the manager's Unix socket names and layout: every socket ends in ``.sock``, carries an ``-http`` marker when it speaks HTTP, and lives in ``queue/sockets/``. The sockets that were under ``queue/db/``, ``queue/tasks/`` and ``queue/cluster/`` moved there, leaving those directories holding only their data. An upgraded installation keeps the old socket files as dead entries until a clean install.
-  `#38862 <https://github.com/wazuh/wazuh/issues/38862>`__ Disabled ``allow_run_as`` on the ``wazuh`` API default user. Authorization context login is only used by the dashboard, which authenticates as ``wazuh-internal-client``; the ``wazuh`` account no longer resolves an authorization context into roles, and ``POST /security/user/authenticate/run_as`` answers it with the documented 403/6004. ``wazuh-internal-client`` is unchanged. The new value applies to an ``rbac.db`` seeded from the defaults — a fresh installation or a ``rbac_control factory-reset``; a database preserved across a package upgrade keeps the flag it already had. A deployment that pointed the dashboard at ``wazuh`` with ``run_as`` enabled must either use ``wazuh-internal-client`` or re-enable the flag with ``PUT /security/users/1/run_as``.
-  `#38862 <https://github.com/wazuh/wazuh/issues/38862>`__ Extended ``/var/wazuh-manager/bin/rbac_control change-password`` so it can be driven without a terminal, which the installation password tools need: ``--user`` selects a single default user, ``--password-file`` reads that user's new password from the first line of a file (or from the standard input with ``-``), and ``--passwords-file`` reads a JSON object mapping default usernames to their new passwords and applies all of them in one execution. Passwords are never accepted on the command line. With no option the command keeps prompting for each password, and it now exits non-zero when any requested change was not applied.
-  `#39151 <https://github.com/wazuh/wazuh/pull/39151>`__ Updated the embedded Python interpreter to 3.12.14 and refreshed its dependencies (``aiohttp``, ``cryptography``, ``pip`` and ``setuptools``). ``setuptools`` 84.0.0 no longer ships ``pkg_resources``, removed upstream in 82.0.0, so ``google-cloud-storage`` was upgraded from 1.44.0 to 2.19.0 — the version it pinned imported that module and would have broken the gcloud bucket integration at import time.
-  `#41453 <https://github.com/wazuh/wazuh/pull/41453>`__ Updated the embedded Python dependencies to fix known vulnerabilities: ``aiohttp`` 3.14.4, ``anyio`` 4.14.2, ``certifi`` 2026.10.18, ``multidict`` 6.9.1, ``PyJWT`` 2.15.0, ``setuptools`` 84.1.0, ``urllib3`` 2.8.0 and ``Werkzeug`` 3.1.9. ``yarl`` was raised to 1.25.1, the minimum ``aiohttp`` 3.14.4 requires.
-  `#41536 <https://github.com/wazuh/wazuh/pull/41536>`__ Updated the embedded Python interpreter from 3.12.14 to 3.12.16, which fixes the vulnerabilities reported against 3.12.14 that have a 3.12 fix.
-  `#38992 <https://github.com/wazuh/wazuh/issues/38992>`__ Changed the manager to stop generating its own TLS certificates: neither ``install.sh``, the DEB/RPM scriptlets, ``wazuh-manager-remoted`` nor ``wazuh-manager-authd`` create ``remoted.pem``/``remoted-key.pem`` any more. The listener pair and the CA that signs it (``root-ca.pem``) are provisioned externally, with the Wazuh installation assistant (``wazuh-certs-tool``), and the manager fails closed without them: ``wazuh-manager-control start`` stops with ``(1244) … '/remote/https/certificate': file not found`` and a provisioning hint, and ``wazuh-manager-remoted`` refuses to start when the service user cannot read the files.
-  `#38994 <https://github.com/wazuh/wazuh/issues/38994>`__ Changed the default RBAC policy ``agents_read`` to include ``enrollment_token:read``, so the roles that already read agents (``readonly``, ``agents_readonly``) can list the enrollment tokens they were being refused. The listing never carries a credential; minting and removing still need ``agents_all``.
-  `#38993 <https://github.com/wazuh/wazuh/issues/38993>`__ Changed the HTTPS agent API's ``401`` to name the authentication failure class: every credential failure keeps the generic message but carries ``WWW-Authenticate: Bearer error="invalid_token", error_description="<class>"`` and the same class as the body's ``code`` (a string on ``401``; other statuses keep the numeric status): ``unknown_agent`` (re-enroll), ``stale_token`` (fix the clock and retry), ``invalid_signature`` (do not re-enroll), ``invalid_request`` (no usable credential), ``token_unknown``/``token_expired``/``token_revoked`` and ``enrollment_key_unavailable`` on ``POST /enroll``. The ``agent`` table of ``global.db`` gains the ``reenroll_secret`` column in the schema itself (no ``user_version`` bump and no upgrade step: 5.0.0 has not shipped, so a ``global.db`` created by an earlier development build lacks the column and must be recreated). The default RBAC policy ``agents_all`` gains ``enrollment_token:create/read/delete``; an ``rbac.db`` created before this change keeps its previous policies, so administrators of such an installation get ``403`` on ``/agents/enrollment-tokens`` until the database is recreated or the actions are added.
-  `#39053 <https://github.com/wazuh/wazuh/issues/39053>`__ Changed the generation of the shared enrollment password (``/etc/wazuh-manager/authd.pass``) to take 32 bytes straight from the CSPRNG (``RAND_bytes``) and hex-encode them to 64 lowercase characters, replacing a final MD5 digest that capped the result at 128 nominal bits however much entropy went into it. ``wazuh-manager-authd`` now refuses to start rather than write a weaker password if the CSPRNG fails, matching the agent key's fail-closed rule. Only newly generated passwords change: an existing ``/etc/wazuh-manager/authd.pass`` is reused untouched, and a password supplied by an administrator is still accepted whatever its shape.
-  `#40337 <https://github.com/wazuh/wazuh/issues/40337>`__ Changed ``wazuh-manager-remoted`` and ``wazuh-manager-db`` to run without chroot, like the other manager daemons: service user ``wazuh-manager``, root ``/``, working directory the installation directory. ``wazuh-manager.service`` confines every daemon instead (``ProtectSystem=full``, ``ReadWritePaths`` limited to the installation directory and ``/etc/wazuh-manager``, ``PrivateTmp``, ``ProtectHome``, ``ProtectKernelTunables``, ``ProtectKernelModules``, ``ProtectControlGroups``), so an installation under ``/home``, ``/root``, ``/run/user`` or ``/tmp`` no longer runs under the unit. The ``remote.https`` TLS paths are opened as validated, relative to the installation directory or absolute. ``wazuh-manager-remoted`` now exits at start, naming the file, when the service user cannot read the CA it publishes on ``GET /cacerts`` (``remote.https.ca_certificate``) or, with client-certificate verification, ``remote.https.ca``, as it already did for the certificate and the key. The installers no longer copy ``etc/localtime`` and ``etc/TIMEZONE`` into the installation directory and the framework uses the system time zone; ``wazuh-manager-db`` keeps SQLite's temporary files in ``tmp/`` of the installation directory, and ``wazuh-manager-apid`` and ``wazuh-manager-clusterd`` run from that directory as well.
-  `#40338 <https://github.com/wazuh/wazuh/issues/40338>`__ Moved the manager configuration from ``/var/wazuh-manager/etc`` to a fixed ``/etc/wazuh-manager``, with no symlink: a custom installation directory moves the installation only, and the generated configuration names the certificates by absolute path (a relative path written by the operator still resolves against the installation directory). ``/etc/wazuh-manager/certs`` is now ``root:wazuh-manager 0750`` with every certificate and key ``root:wazuh-manager 0640``, so no daemon can replace its own TLS material. A DEB purge removes both directories and the account; an RPM erase keeps the configuration as ``*.save`` and hands everything it keeps to ``root:root``. The maintainer scripts and ``wazuh-manager-control`` now rely on shell builtins and coreutils only, the DEB package creates its account with ``groupadd``/``useradd``, and the 4.x refusal also stops a fresh installation on a host that still carries a 4.x manager.
-  `#40339 <https://github.com/wazuh/wazuh/issues/40339>`__ `#2139 <https://github.com/wazuh/wazuh-indexer/pull/2139>`__ Changed the credential resolver, ``/var/wazuh-manager/bin/wazuh-manager-resolve-credentials``, from a shell program to a single Python program on the manager's bundled interpreter, with the standard library, ``cryptography`` and PyYAML only, and no host tool. Each central package now owns its own directory under ``/etc`` and shares no file with the others: ``/etc/wazuh``, the shared ``credentials.env`` and the downloaded ``wazuh-credentials.sh`` are gone. The manager mints and keeps its own CA in ``/etc/wazuh-manager/ca/``, or uses one staged there, issues its server pairs from it, and publishes the CA certificate (never its key) and the Server API passwords in ``/etc/wazuh-manager/export/`` for the dashboard. It imports the indexer's CA from ``/etc/wazuh-indexer/export/`` on the same host, or uses one staged in ``certs/``. The manager authenticates to the indexer with its user and password, so the generated configuration names no client pair; when ``indexer.ssl.certificate`` and ``indexer.ssl.key`` name one, it is staged in ``certs/``, with ``clientAuth``. Pairs may chain through intermediate CAs. The files checked are the ones the daemons are configured to serve (``remote.https``, ``auth``, ``indexer.ssl`` and the Server API's ``api.yaml``), which must be in ``/etc/wazuh-manager/certs``. Every entry is opened without following links and checked for owner and mode, so the service account cannot plant or swap material in the group-writable configuration directory. ``wazuh-manager-control`` runs a read-only ``--check`` before validating the configuration and, on a restart, before stopping anything, then ``--prestart``, which completes what it can and refuses the start on anything missing, invalid or unsafe, naming the file and the reason. The manager packages no longer depend on ``openssl``, ``iproute2``, ``hostname``, ``gawk``, ``util-linux``, ``diffutils``, ``grep``, ``sed`` or ``findutils``: the DEB declares ``libc6 (>= 2.18)`` and ``passwd``, the RPM ``coreutils``. The bundled interpreter takes zlib from ``libwazuhext`` like its other native dependencies, so neither package needs the host's zlib.

   .. Corrected from the upstream changelog: wazuh/wazuh-indexer#2139 stopped the indexer publishing the manager client pair in its export after 5.0.0-rc2, so the entry no longer says the pair is imported from it.

-  `#33378 <https://github.com/wazuh/wazuh/issues/33378>`__ Changed the Wazuh Manager installation path to ``/var/wazuh-manager`` (replacing ``/var/ossec``) and removed agent ID ``000``, fully decoupling agent and manager processes on shared hosts.
-  `#40684 <https://github.com/wazuh/wazuh/issues/40684>`__ Changed the Server API login lockout to count failed attempts per client IP and user instead of per client IP, so failures for one user no longer block the others logging in from the same address, such as the dashboard on an all-in-one host. A client is still blocked for every user after ten times ``max_login_attempts`` failures across all of them.
-  `#33124 <https://github.com/wazuh/wazuh/pull/33124>`__ Removed Filebeat as the log-shipping component; event forwarding now uses native Wazuh manager connectivity to the Wazuh Indexer via ``indexer-connector``.
-  `#30922 <https://github.com/wazuh/wazuh/issues/30922>`__ Removed deprecated manager daemons: ``ossec-authd``, ``wazuh-agentlessd``, ``wazuh-maild``, ``wazuh-dbd``.
-  `#30924 <https://github.com/wazuh/wazuh/issues/30924>`__ Removed deprecated C CLI tools: ``manage_agents``, ``agent-auth``.
-  `#31028 <https://github.com/wazuh/wazuh/issues/31028>`__ Removed OpenSCAP server-side module.
-  `#31299 <https://github.com/wazuh/wazuh/issues/31299>`__ Removed inventory-related API endpoints.
-  `#28425 <https://github.com/wazuh/wazuh/issues/28425>`__ Removed legacy API security configuration endpoints.
-  `#35908 <https://github.com/wazuh/wazuh/issues/35908>`__ Removed SELinux integration from the manager.
-  `#38024 <https://github.com/wazuh/wazuh/issues/38024>`__ Removed the ``GET /agents/{agent_id}/stats/{component}`` API endpoint. Agent statistics are read from the ``wazuh-agent-stats`` index.
-  `#38589 <https://github.com/wazuh/wazuh/issues/38589>`__ Removed the ``wazuh-manager-monitord`` daemon, along with the ``monitor`` component of the active configuration endpoints, which its socket served.
-  `#38589 <https://github.com/wazuh/wazuh/issues/38589>`__ Removed the ``<global><agents_disconnection_alert_time>`` option. A configuration that still includes it fails to start.
-  `#38992 <https://github.com/wazuh/wazuh/issues/38992>`__ Removed the certificate-generation mode (``-C``, ``-B``, ``-K``, ``-X``, ``-S``) of ``wazuh-manager-remoted`` and ``wazuh-manager-authd``, and the ``USER_CREATE_SSL_CERT`` and ``USER_GENERATE_AUTHD_CERT`` installation variables.
-  `#39554 <https://github.com/wazuh/wazuh/issues/39554>`__ Removed the built-in ``wazuh-manager``/``wazuh-manager`` indexer credential: the indexer connector no longer falls back to it when the keystore is empty, and ``queue/sockets/keystore.sock`` no longer answers the literal ``wazuh-manager`` for a key nobody set. Both made "not set" indistinguishable from "set to a password everyone knows"; an absent credential is now an error the resolver reports by name before any daemon starts.

Wazuh agent
^^^^^^^^^^^

-  `#29533 <https://github.com/wazuh/wazuh/issues/29533>`__ `#31838 <https://github.com/wazuh/wazuh/issues/31838>`__ Added local state persistence for agent modules (FIM, System Inventory, SCA), removing the dependency on ``rsync`` with the Wazuh manager and reducing network traffic and server-side processing overhead.
-  `#37828 <https://github.com/wazuh/wazuh/issues/37828>`__ `#37830 <https://github.com/wazuh/wazuh/issues/37830>`__ `#37832 <https://github.com/wazuh/wazuh/issues/37832>`__ `#37833 <https://github.com/wazuh/wazuh/issues/37833>`__ `#37834 <https://github.com/wazuh/wazuh/issues/37834>`__ `#37835 <https://github.com/wazuh/wazuh/issues/37835>`__ `#37836 <https://github.com/wazuh/wazuh/issues/37836>`__ Added an agent HTTPS client covering the ``/control`` lifecycle, the ``/stateless`` and ``/stateful`` data planes, ``/download`` for centralized configuration and WPK packages, task dispatch with durable deduplication, and remote upgrade, with AES-CMAC request signing and fail-closed TLS validation.
-  `#32152 <https://github.com/wazuh/wazuh/issues/32152>`__ Added the ``agent_info`` module, the agent's single source of truth for its own metadata (id, name, version, OS, groups, cluster), persisted locally and attached to every module's events.
-  `#37843 <https://github.com/wazuh/wazuh/issues/37843>`__ Added periodic ``/stats`` and ``/config`` push, reporting every module's statistics and configuration in a single aggregated document per endpoint, behind two ``ossec.conf`` toggles that are off by default.
-  `#40125 <https://github.com/wazuh/wazuh/pull/40125>`__ Added an active response ``allowlist``; responses never target the manager or loopback.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ Agents now re-enroll with a per-agent secret stored at ``etc/reenroll.secret``, keeping their agent id.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ An agent re-enrolls only when the manager reports that it no longer knows the agent; every other authentication failure is retried with the credential the agent already holds.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ An enrollment token the manager refuses is now logged with its token id, so operators know which one to re-mint.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ An agent keeps its enrollment token when the manager reports only that enrollment is disabled.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ An agent whose re-enrollment secret the manager refuses falls back to the configured credential, so a rebuilt manager does not require visiting every endpoint.
-  `#41415 <https://github.com/wazuh/wazuh/issues/41415>`__ Added a warning naming the manager addresses an upgraded agent drops when its legacy ``<client>`` block lists several.
-  `#39407 <https://github.com/wazuh/wazuh/issues/39407>`__ Added Enroll and Update CA actions to the Windows agent tray GUI (``win32ui``), enrolling or refreshing the trust anchor from a pasted token.
-  `#40349 <https://github.com/wazuh/wazuh/pull/40349>`__ Added the ``wazuh_modules.socket_timeout`` internal option (default 1 s), bounding how long a local client of ``wazuh-modulesd`` can stay silent while sending its request or reading the reply.
-  `#37844 <https://github.com/wazuh/wazuh/issues/37844>`__ The FIM synchronization queue flush batch size, flush interval and WAL auto-checkpoint threshold can now be set through internal options; the defaults are unchanged.
-  `#38465 <https://github.com/wazuh/wazuh/issues/38465>`__ Changed agent enrollment to consume the manager's HTTPS ``POST /enroll`` endpoint instead of the legacy ``A:``/``K:`` protocol over TCP/1515, reusing the same ``<agent><ssl>``/``<agent><server>`` transport as the rest of the agent's HTTPS traffic.
-  `#38624 <https://github.com/wazuh/wazuh/issues/38624>`__ Changed the ``WAZUH_MANAGER_ENDPOINT`` installation variable to carry the whole connection target — ``host[:port][/prefix]``, with only the address mandatory — which the DEB/RPM, source and MSI installers write verbatim into the agent's single ``<endpoint>`` setting. It supersedes ``WAZUH_MANAGER`` and ``WAZUH_MANAGER_PORT`` when set, and those keep working unchanged when it is not. A trailing slash (``host/``) opts out of the reverse-proxy prefix. Replaces the variable's previous prefix-only meaning.
-  `#34849 <https://github.com/wazuh/wazuh/issues/34849>`__ Changed Vulnerability Detection to use the Wazuh Indexer as the sole authoritative CVE data source, removing direct CTI network access from the agent-side Vulnerability Detector.
-  `#33199 <https://github.com/wazuh/wazuh/issues/33199>`__ Adjusted agent-side Vulnerability Detector inventory emission and synchronization (OS, packages, hotfixes) to align with the updated VD behavior in Wazuh 5.0.
-  `#31478 <https://github.com/wazuh/wazuh/issues/31478>`__ Simplified rootcheck: removed the server-side database, sync path, and API surface; findings are now indexed through the standard alert pipeline.
-  `#38589 <https://github.com/wazuh/wazuh/issues/38589>`__ Changed the shared log-rotation helper so a rotation whose target directory cannot be created is reported and skipped instead of terminating the daemon. This also applies to the agent's own log rotation, which previously exited on that error and was restarted by the service manager.
-  `#33382 <https://github.com/wazuh/wazuh/issues/33382>`__ Updated logcollector file-tailing initial read strategy for more consistent behavior across log rotation scenarios.
-  `#34462 <https://github.com/wazuh/wazuh/issues/34462>`__ Updated Windows Event Channel log collection to emit native XML from ``EvtRender()`` without an XML declaration header.
-  `#35330 <https://github.com/wazuh/wazuh/issues/35330>`__ Increased default limits for agent event throughput and inventory message sizes.
-  `#35880 <https://github.com/wazuh/wazuh/issues/35880>`__ Reduced ``wazuh-agent`` Debian package dependencies, removing ``adduser``, ``lsb-release``, and ``debconf``.
-  `#35471 <https://github.com/wazuh/wazuh/issues/35471>`__ Standardized agent-start and buffer-status events to a WCS-aligned JSON format.
-  `#41275 <https://github.com/wazuh/wazuh/issues/41275>`__ Changed the command wodle to send output longer than 64 KB in several events instead of truncating it.
-  `#39274 <https://github.com/wazuh/wazuh/issues/39274>`__ Extended the Windows agent's default FIM registry ignore list to exclude the OS telemetry under ``HKLM\System\CurrentControlSet\Services``.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ The 5.0 package upgrade deletes ``etc/authd.pass`` from the endpoint. **Operators who rotate it should know it disappears at upgrade.**
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ A fresh 5.0 install no longer creates ``etc/authd.pass``.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ ``WAZUH_REGISTRATION_PASSWORD`` is no longer used; the installer logs that it was ignored.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ An enrollment password stored outside the default path is left in place.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ The installers no longer add an ``<authorization_pass_path>`` element naming the default password file.
-  `#39064 <https://github.com/wazuh/wazuh/issues/39064>`__ An agent enrolled before the upgrade keeps working on its existing key, but must be re-pointed with an enrollment token to obtain a re-enrollment secret.
-  `#39406 <https://github.com/wazuh/wazuh/issues/39406>`__ Changed the Windows agent tray GUI (``win32ui``) to display the manager address and enrollment key read-only, removing the ``Save`` button and its unverified write path.
-  `#40120 <https://github.com/wazuh/wazuh/issues/40120>`__ Renamed the Windows agent Start menu folder from ``OSSEC`` to ``Wazuh`` and the agent GUI shortcut from ``Manage Agent`` to ``Wazuh Agent Manager``.
-  `#40120 <https://github.com/wazuh/wazuh/issues/40120>`__ Upgrades remove the agent shortcuts left in the legacy ``OSSEC`` Start menu folder, and the folder itself when nothing else is left in it.
-  `#40121 <https://github.com/wazuh/wazuh/issues/40121>`__ The Windows agent GUI shows ``(no manager configured)`` instead of a placeholder or empty endpoint.
-  `#40121 <https://github.com/wazuh/wazuh/issues/40121>`__ With no manager configured, **Manage** > **Start** and **Restart** in the Windows agent GUI report "check config" instead of starting an agent that exits at once.
-  `#40121 <https://github.com/wazuh/wazuh/issues/40121>`__ The Windows installer's no-token message points to **Manage** > **Enroll** in the agent GUI or to ``wazuh-agent-auth.exe``.
-  `#40121 <https://github.com/wazuh/wazuh/issues/40121>`__ Windows installer lines in ``ossec.log`` use the agent's ``yyyy/mm/dd hh:mm:ss`` timestamp.
-  `#40681 <https://github.com/wazuh/wazuh/issues/40681>`__ The deb, rpm and macOS installers' no-token message ends with the ``wazuh-agent-auth`` command that enrolls the agent, and an agent that refuses to start because it was never enrolled says how to enroll it, with ``(4128)``.
-  `#40349 <https://github.com/wazuh/wazuh/pull/40349>`__ Changed the AWS module to pass inline ``access_key``/``secret_key`` to its script through the environment instead of the command line.
-  `#40531 <https://github.com/wazuh/wazuh/issues/40531>`__ Aligned ``host.os.kernel``, ``host.os.display_version`` and ``host.os.full`` in the syscollector system inventory with the inventory schema.
-  `#42062 <https://github.com/wazuh/wazuh/pull/42062>`__ The Windows agent binaries are built with the stack protector (``-fstack-protector-strong``).
-  `#30435 <https://github.com/wazuh/wazuh/issues/30435>`__ Removed deprecated agent binaries and legacy modules as part of the Wazuh 5.0 agent cleanup.
-  `#31582 <https://github.com/wazuh/wazuh/issues/31582>`__ Removed NSIS-based Windows agent installer; Windows agent now ships exclusively as an MSI package.
-  `#38091 <https://github.com/wazuh/wazuh/issues/38091>`__ `#38465 <https://github.com/wazuh/wazuh/issues/38465>`__ Removed the ``<enrollment><auto_method>`` option; enrollment now always requires TLS 1.3, so there is nothing left for it to negotiate down to.

   .. Corrected from the upstream changelog: #38465 removed the enrollment ssl_cipher option, which the agent now ignores, so the entry no longer says that the option expects a TLS 1.3 ciphersuite list.

-  `#38465 <https://github.com/wazuh/wazuh/issues/38465>`__ Removed the ``<enrollment>`` ``manager_address``, ``port``, ``interface_index``, ``ssl_cipher``, ``server_ca_path``, ``agent_certificate_path``, and ``agent_key_path`` options; enrollment now always targets the same manager and TLS configuration as the rest of the agent's HTTPS traffic. A 4.x ``ossec.conf`` carrying them still parses without error after an in-place upgrade.

   .. Corrected from the upstream changelog: the entry names server_ca_path, not server_certificate_path, as the removed option, as wazuh/wazuh 5.0.0 src/config/src/client-config.c lists it.
-  `#39674 <https://github.com/wazuh/wazuh/issues/39674>`__ Deprecated the 4.x FIM, Syscollector, SCA and agent options that no longer have any effect; an upgraded ``ossec.conf`` that still sets them loads with a deprecation warning.
-  `#38600 <https://github.com/wazuh/wazuh/issues/38600>`__ Removed the default ``netstat`` and ``last`` command monitoring entries, which depend on binaries not present on every supported platform (e.g. minimal container images), causing repeated failed executions every ``frequency`` cycle.
-  `#39279 <https://github.com/wazuh/wazuh/issues/39279>`__ Removed the default ``df -P`` command monitoring entry, which reported disk usage/capacity with no security relevance every ``frequency`` cycle. Also removed the stale ``df -P``, ``netstat``, and ``last`` entries from ``etc/ossec-agent.conf``, the fallback configuration installed by ``install.sh`` when template generation fails on a source install.

Wazuh indexer
^^^^^^^^^^^^^

-  `#1995 <https://github.com/wazuh/wazuh-indexer/issues/1995>`__ Bundle the Wazuh Engine in the Wazuh Indexer packages and Docker images, and manage its lifecycle with the ``wazuh-indexer`` service.
-  `#1105 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1105>`__ Bundle CTI content snapshots in the Wazuh Indexer packages.
-  `#1927 <https://github.com/wazuh/wazuh-indexer/issues/1927>`__ `#1975 <https://github.com/wazuh/wazuh-indexer/issues/1975>`__ Generate indexer credentials and TLS material at install time instead of shipping defaults.
-  `#462 <https://github.com/wazuh/wazuh-indexer-plugins/issues/462>`__ `#1538 <https://github.com/wazuh/wazuh-indexer/issues/1538>`__ `#528 <https://github.com/wazuh/wazuh-indexer-plugins/issues/528>`__ `#1422 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1422>`__ `#1195 <https://github.com/wazuh/wazuh-indexer/issues/1195>`__ Add default Wazuh Indexer users and roles.
-  `#1636 <https://github.com/wazuh/wazuh-indexer/issues/1636>`__ `#1662 <https://github.com/wazuh/wazuh-indexer/issues/1662>`__ `#2007 <https://github.com/wazuh/wazuh-indexer/issues/2007>`__ `#1249 <https://github.com/wazuh/wazuh-indexer/issues/1249>`__ `#1782 <https://github.com/wazuh/wazuh-indexer/issues/1782>`__ Add performance improvements & default configurations.
-  `#1299 <https://github.com/wazuh/wazuh-indexer/issues/1299>`__ `#1365 <https://github.com/wazuh/wazuh-indexer/issues/1365>`__ Add support for ARM architecture in Wazuh Indexer Docker images.
-  `#1576 <https://github.com/wazuh/wazuh-indexer/issues/1576>`__ Add ``workload-management`` plugin.
-  `#1271 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1271>`__ Add ``opensearch-custom-codecs`` plugin.
-  `#857 <https://github.com/wazuh/wazuh-indexer/issues/857>`__ Add ``wazuh-indexer-setup`` plugin.
-  `#1996 <https://github.com/wazuh/wazuh-indexer/issues/1996>`__ Add ``wazuh-indexer-content-manager`` plugin.
-  `#1 <https://github.com/wazuh/wazuh-indexer-reporting/issues/1>`__ `#999 <https://github.com/wazuh/wazuh-indexer/issues/999>`__ Add ``wazuh-indexer-reports-scheduler`` plugin, replacing ``opensearch-reports-scheduler``.
-  `#1 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/1>`__ `#1270 <https://github.com/wazuh/wazuh-indexer/issues/1270>`__ Add ``wazuh-indexer-security-analytics`` plugin, a fork of ``opensearch-security-analytics``.
-  `#1 <https://github.com/wazuh/wazuh-indexer-alerting/issues/1>`__ Add ``wazuh-indexer-alerting`` plugin, replacing ``opensearch-alerting``.
-  `#1 <https://github.com/wazuh/wazuh-indexer-security/issues/1>`__ `#2184 <https://github.com/wazuh/wazuh-indexer/issues/2184>`__ Add ``wazuh-indexer-security`` plugin, a fork of ``opensearch-security``, replacing the Maven Central release.
-  `#2 <https://github.com/wazuh/wazuh-indexer-notifications/issues/2>`__ `#1335 <https://github.com/wazuh/wazuh-indexer/issues/1335>`__ Add ``wazuh-indexer-notifications`` and ``wazuh-indexer-notifications-core`` plugins, replacing ``opensearch-notifications`` and ``opensearch-notifications-core``.
-  `#2020 <https://github.com/wazuh/wazuh-indexer/issues/2020>`__ Keep the indexer's credentials, CA and what it publishes for the other components under ``/etc/wazuh-indexer`` (``export/``, ``ca/``, ``local.env``) instead of the shared ``/etc/wazuh``, make the configuration directory root-owned, run ``securityadmin`` as root, issue every certificate through ``openssl ca`` (ten years, backdated one day), and declare only ``openssl``, ``iproute`` and the account tools as host dependencies.
-  `#874 <https://github.com/wazuh/wazuh-indexer/issues/874>`__ `#1000 <https://github.com/wazuh/wazuh-indexer/issues/1000>`__ `#1086 <https://github.com/wazuh/wazuh-indexer/issues/1086>`__ `#1177 <https://github.com/wazuh/wazuh-indexer/issues/1177>`__ `#1207 <https://github.com/wazuh/wazuh-indexer/issues/1207>`__ `#1284 <https://github.com/wazuh/wazuh-indexer/issues/1284>`__ `#1332 <https://github.com/wazuh/wazuh-indexer/issues/1332>`__ `#1410 <https://github.com/wazuh/wazuh-indexer/issues/1410>`__ `#1341 <https://github.com/wazuh/wazuh-indexer/issues/1341>`__ Upgrade to OpenSearch 3.6.0 and JDK 25.
-  `#1653 <https://github.com/wazuh/wazuh-indexer/issues/1653>`__ `#1661 <https://github.com/wazuh/wazuh-indexer/issues/1661>`__ Refuse package upgrades from Wazuh Indexer 4.x, which require a clean installation.
-  `#1927 <https://github.com/wazuh/wazuh-indexer/issues/1927>`__ Ship the ``admin``, ``kibanaserver`` and ``wazuh-manager`` users without a usable password hash.
-  `#1670 <https://github.com/wazuh/wazuh-indexer/issues/1670>`__ Enable memory locking (``bootstrap.memory_lock``) by default.
-  `#1080 <https://github.com/wazuh/wazuh-indexer/issues/1080>`__ Disable multi-tenancy by default.
-  `#1572 <https://github.com/wazuh/wazuh-indexer/issues/1572>`__ Set ``OPENSEARCH_TMPDIR`` to ``/var/lib/wazuh-indexer/tmp`` to avoid exhausting the ``/tmp`` partition.
-  `#1581 <https://github.com/wazuh/wazuh-indexer/issues/1581>`__ Log the disabled automatic import of dangling indices at ``INFO`` instead of ``WARN`` on every startup.
-  `#1998 <https://github.com/wazuh/wazuh-indexer/issues/1998>`__ Enable transport hostname verification (``transport.ssl.enforce_hostname_verification``) by default.
-  `#2062 <https://github.com/wazuh/wazuh-indexer/issues/2062>`__ Set ``path.repo`` to ``/var/lib/wazuh-indexer/backup`` and ship that directory, so a filesystem snapshot repository can be registered without editing ``opensearch.yml`` and restarting.
-  `#2040 <https://github.com/wazuh/wazuh-indexer/issues/2040>`__ Store the security plugin's audit events by default in the ``security-auditlogs`` data stream, deleted after 90 days.
-  `#2148 <https://github.com/wazuh/wazuh-indexer/issues/2148>`__ Set the alerting, ``MergeSchedulerConfig`` and ``PluginsService`` loggers to ``WARN`` by default to stop INFO lines repeated on every monitor run.
-  `#893 <https://github.com/wazuh/wazuh-indexer/issues/893>`__ `#874 <https://github.com/wazuh/wazuh-indexer/issues/874>`__ Remove deprecated OpenSearch settings in 3.0.0 from ``opensearch.yml``.
-  `#891 <https://github.com/wazuh/wazuh-indexer/issues/891>`__ Remove ``opensearch-performance-analyzer`` plugin.
-  `#1272 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1272>`__ Remove ``opensearch-anomaly-detection`` plugin.
-  `#1272 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1272>`__ Remove ``opensearch-asynchronous-search`` plugin.
-  `#1577 <https://github.com/wazuh/wazuh-indexer/issues/1577>`__ Remove ``opensearch-knn`` plugin.
-  `#1582 <https://github.com/wazuh/wazuh-indexer/issues/1582>`__ Remove ``opensearch-ml`` plugin.
-  `#1577 <https://github.com/wazuh/wazuh-indexer/issues/1577>`__ Remove ``opensearch-neural-search`` plugin.
-  `#1272 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1272>`__ Remove ``opensearch-observability`` plugin.
-  `#1580 <https://github.com/wazuh/wazuh-indexer/issues/1580>`__ Remove ``opensearch-sql`` plugin.
-  `#1927 <https://github.com/wazuh/wazuh-indexer/issues/1927>`__ Remove the OpenSearch demo users ``anomalyadmin``, ``kibanaro``, ``logstash``, ``readall`` and ``snapshotrestore``, and the demo role mappings, including ``own_index`` for every user.


Plugins
~~~~~~~

-  `#1 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1>`__ `#3 <https://github.com/wazuh/wazuh-indexer-plugins/issues/3>`__ `#13 <https://github.com/wazuh/wazuh-indexer-plugins/issues/13>`__ Initialize ``wazuh-indexer-plugins`` repository.
-  `#522 <https://github.com/wazuh/wazuh-indexer-plugins/issues/522>`__ `#558 <https://github.com/wazuh/wazuh-indexer-plugins/issues/558>`__ `#586 <https://github.com/wazuh/wazuh-indexer-plugins/issues/586>`__ `#630 <https://github.com/wazuh/wazuh-indexer-plugins/issues/630>`__ `#723 <https://github.com/wazuh/wazuh-indexer-plugins/issues/723>`__ `#850 <https://github.com/wazuh/wazuh-indexer-plugins/issues/850>`__ `#1001 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1001>`__ `#1341 <https://github.com/wazuh/wazuh-indexer/issues/1341>`__ Compatibility with OpenSearch 3.6.0.
-  `#434 <https://github.com/wazuh/wazuh-indexer-plugins/issues/434>`__ `#466 <https://github.com/wazuh/wazuh-indexer-plugins/issues/466>`__ `#533 <https://github.com/wazuh/wazuh-indexer-plugins/issues/533>`__ `#1249 <https://github.com/wazuh/wazuh-indexer/issues/1249>`__ Create the Wazuh index templates, indices and index management policies at startup.
-  `#831 <https://github.com/wazuh/wazuh-indexer-plugins/issues/831>`__ Add ``wazuh-events-raw-v5`` data stream.
-  `#832 <https://github.com/wazuh/wazuh-indexer-plugins/issues/832>`__ `#1348 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1348>`__ Add ``wazuh-events-v5-unclassified`` data stream for events without a category.
-  `#72 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/72>`__ `#1220 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1220>`__ `#1334 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1334>`__ Add ``wazuh-findings-v5-*`` data streams with WCS-compliant findings and case management fields.
-  `#884 <https://github.com/wazuh/wazuh-indexer-plugins/issues/884>`__ Add ``wazuh-active-responses`` data stream.
-  `#940 <https://github.com/wazuh/wazuh-indexer-plugins/issues/940>`__ `#1110 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1110>`__ `#1235 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1235>`__ Add metrics and monitoring data streams.
-  `#511 <https://github.com/wazuh/wazuh-indexer-plugins/issues/511>`__ `#351 <https://github.com/wazuh/wazuh-indexer-plugins/issues/351>`__ Add SCA stateful index.
-  `#1419 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1419>`__ Add ``wazuh-agent-config`` index.
-  `#1425 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1425>`__ Add ``wazuh-agent-stats`` index.
-  `#1422 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1422>`__ Add AI assistant support.
-  `#276 <https://github.com/wazuh/wazuh-indexer/issues/276>`__ Add cross-account support to the Amazon Security Lake integration.
-  `#1213 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1213>`__ Add data retention policies for stream indices.
-  `#553 <https://github.com/wazuh/wazuh-indexer-plugins/issues/553>`__ `#584 <https://github.com/wazuh/wazuh-indexer-plugins/issues/584>`__ `#590 <https://github.com/wazuh/wazuh-indexer-plugins/issues/590>`__ `#605 <https://github.com/wazuh/wazuh-indexer-plugins/issues/605>`__ `#606 <https://github.com/wazuh/wazuh-indexer-plugins/issues/606>`__ `#851 <https://github.com/wazuh/wazuh-indexer-plugins/issues/851>`__ `#1096 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1096>`__ `#754 <https://github.com/wazuh/wazuh-indexer-plugins/issues/754>`__ `#638 <https://github.com/wazuh/wazuh-indexer-plugins/issues/638>`__ `#875 <https://github.com/wazuh/wazuh-indexer-plugins/issues/875>`__ `#1413 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1413>`__ `#1688 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1688>`__ `#1841 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1841>`__ Add the WCS definition of the event data streams, with categories, integration, enrichment, compliance and event correlation fields.
-  `#981 <https://github.com/wazuh/wazuh-indexer-plugins/issues/981>`__ `#983 <https://github.com/wazuh/wazuh-indexer-plugins/issues/983>`__ `#989 <https://github.com/wazuh/wazuh-indexer-plugins/issues/989>`__ Add missing ``indicator.feed.name`` and vulnerability fields to the WCS.
-  `#515 <https://github.com/wazuh/wazuh-indexer-plugins/issues/515>`__ `#576 <https://github.com/wazuh/wazuh-indexer-plugins/issues/576>`__ `#560 <https://github.com/wazuh/wazuh-indexer-plugins/issues/560>`__ Add checksum, metadata and ``state.modified_at`` fields to the stateful indices.
-  `#870 <https://github.com/wazuh/wazuh-indexer-plugins/issues/870>`__ `#1105 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1105>`__ `#961 <https://github.com/wazuh/wazuh-indexer-plugins/issues/961>`__ `#1069 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1069>`__ Initialize CTI content from the bundled snapshots and keep it up to date with scheduled and on-demand updates.
-  `#735 <https://github.com/wazuh/wazuh-indexer-plugins/issues/735>`__ `#753 <https://github.com/wazuh/wazuh-indexer-plugins/issues/753>`__ `#829 <https://github.com/wazuh/wazuh-indexer-plugins/issues/829>`__ Download IoCs from the CTI API and deliver them to the Wazuh Engine.
-  `#325 <https://github.com/wazuh/wazuh-indexer-plugins/issues/325>`__ Download the CTI vulnerability feed.
-  `#812 <https://github.com/wazuh/wazuh-indexer-plugins/issues/812>`__ `#37 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/37>`__ `#38 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/38>`__ `#869 <https://github.com/wazuh/wazuh-indexer-plugins/issues/869>`__ `#1170 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1170>`__ `#1103 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1103>`__ Add content spaces (``draft``, ``test``, ``custom``, ``standard``) and the REST API to manage, promote and reset user-generated rules, decoders, integrations and KVDBs.
-  `#756 <https://github.com/wazuh/wazuh-indexer-plugins/issues/756>`__ `#796 <https://github.com/wazuh/wazuh-indexer-plugins/issues/796>`__ Add Engine filters index and API.
-  `#833 <https://github.com/wazuh/wazuh-indexer-plugins/issues/833>`__ Add support for Engine settings.
-  `#918 <https://github.com/wazuh/wazuh-indexer-plugins/issues/918>`__ `#993 <https://github.com/wazuh/wazuh-indexer-plugins/issues/993>`__ `#1376 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1376>`__ Load the ``standard``, ``test`` and ``custom`` spaces into the Wazuh Engine of every cluster node when their hash changes.
-  `#1029 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1029>`__ Synchronize CTI integrations and rules with Security Analytics and create a threat detector for each integration.
-  `#1356 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1356>`__ Add integration mode to enable or disable integrations and their threat detectors.
-  `#56 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/56>`__ Add rule testing to the logtest endpoint.
-  `#1042 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1042>`__ `#1218 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1218>`__ Add telemetry ping job reporting the environment's identity and version to the CTI API.
-  `#1010 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1010>`__ Add version check endpoint.
-  `#1084 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1084>`__ Add YAML representation for ruleset resources.
-  `#1276 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1276>`__ Add configurable resource creation limits.
-  `#1277 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1277>`__ Add settings to disable on-demand updates and policy updates for every user.
-  `#1585 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1585>`__ Add plugin settings for the operational constants of the Setup and Content Manager plugins.
-  `#1710 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1710>`__ Add an endpoint that lists a space's resources grouped by pipeline phase (``GET /_plugins/_content_manager/policy/resources``).
-  `#1820 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1820>`__ Stamp the schema and compatibility versions into every index template and the indices created from it, and check their bumps in CI.
-  `#1821 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1821>`__ Detect at every boot the indices created from an older schema version, record their status in ``.wazuh-setup-status`` and keep the readiness marker at ``running`` until they are upgraded.
-  `#1823 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1823>`__ Back the stateful indices with a write alias over a ``<name>-a`` index, so a breaking schema change can be applied by a rebuild and an atomic alias switch.
-  `#1822 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1822>`__ Apply the shipped mappings and dynamic settings in place to the indices created from an older but compatible schema version, and roll over the data streams whose schema change is breaking, on the first boot after a package upgrade.
-  `#1824 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1824>`__ Rebuild the stateful indices behind their write alias on a breaking schema change, blocking writes only for the final catch-up copy and the alias flip, and resume an interrupted rebuild on the next boot.
-  `#1810 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1810>`__ Customize the settings of the Wazuh index templates and replace the default ISM policies through ``setup.yml``.
-  `#529 <https://github.com/wazuh/wazuh-indexer-plugins/issues/529>`__ `#1538 <https://github.com/wazuh/wazuh-indexer/issues/1538>`__ `#1927 <https://github.com/wazuh/wazuh-indexer/issues/1927>`__ `#1960 <https://github.com/wazuh/wazuh-indexer/issues/1960>`__ `#1975 <https://github.com/wazuh/wazuh-indexer/issues/1975>`__ `#1976 <https://github.com/wazuh/wazuh-indexer/issues/1976>`__ `#934 <https://github.com/wazuh/wazuh-indexer-plugins/issues/934>`__ `#1240 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1240>`__ `#1530 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1530>`__ `#1656 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1656>`__ `#1692 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1692>`__ `#1707 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1707>`__ Add the Wazuh indexer 5.x documentation.
-  `#1716 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1716>`__ Add agent groups and host metadata fields to the ``wazuh-agent-stats`` and ``wazuh-agent-config`` indices.
-  `#1198 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1198>`__ Record the time of the last content update of each CTI consumer and of the last CTI check.
-  `#1722 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1722>`__ Add endpoints to clear a space's normalization or detection resources separately (``DELETE /_plugins/_content_manager/space/{space}/normalization``, ``DELETE /_plugins/_content_manager/space/{space}/detection``).
-  `#1284 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1284>`__ `#1354 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1354>`__ `#1793 <https://github.com/wazuh/wazuh-indexer/issues/1793>`__ `#1817 <https://github.com/wazuh/wazuh-indexer/issues/1817>`__ `#1818 <https://github.com/wazuh/wazuh-indexer/issues/1818>`__ Unify the default settings of Wazuh indices for All-in-One deployments, auto-expanding to one replica on multi-node clusters.
-  `#1271 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1271>`__ Use the ``zstd`` codec by default for indices created by Wazuh plugins.
-  `#1328 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1328>`__ Reduce the in-memory TTL of deleted documents on stateful indices.
-  `#599 <https://github.com/wazuh/wazuh-indexer-plugins/issues/599>`__ Upgrade the WCS to ECS 9.1.0.
-  `#482 <https://github.com/wazuh/wazuh-indexer-plugins/issues/482>`__ `#975 <https://github.com/wazuh/wazuh-indexer/issues/975>`__ `#1068 <https://github.com/wazuh/wazuh-indexer/issues/1068>`__ `#1114 <https://github.com/wazuh/wazuh-indexer/issues/1114>`__ Migrate WCS changes from 4.x.
-  `#650 <https://github.com/wazuh/wazuh-indexer-plugins/issues/650>`__ Replace time-series indices with data streams.
-  `#506 <https://github.com/wazuh/wazuh-indexer-plugins/issues/506>`__ Rework the FIM indices.
-  `#775 <https://github.com/wazuh/wazuh-indexer-plugins/issues/775>`__ Move ``agent`` fields under ``wazuh``.
-  `#477 <https://github.com/wazuh/wazuh-indexer-plugins/issues/477>`__ `#539 <https://github.com/wazuh/wazuh-indexer-plugins/issues/539>`__ `#547 <https://github.com/wazuh/wazuh-indexer-plugins/issues/547>`__ `#562 <https://github.com/wazuh/wazuh-indexer-plugins/issues/562>`__ `#582 <https://github.com/wazuh/wazuh-indexer-plugins/issues/582>`__ `#641 <https://github.com/wazuh/wazuh-indexer-plugins/issues/641>`__ `#697 <https://github.com/wazuh/wazuh-indexer-plugins/issues/697>`__ `#741 <https://github.com/wazuh/wazuh-indexer-plugins/issues/741>`__ `#811 <https://github.com/wazuh/wazuh-indexer-plugins/issues/811>`__ `#906 <https://github.com/wazuh/wazuh-indexer-plugins/issues/906>`__ `#1015 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1015>`__ `#1123 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1123>`__ `#298 <https://github.com/wazuh/wazuh-indexer-plugins/issues/298>`__ `#372 <https://github.com/wazuh/wazuh-indexer-plugins/issues/372>`__ `#1653 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1653>`__ Update third-party integrations to their latest versions.
-  `#1736 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1736>`__ Swap ``@timestamp`` to ``date_nanos``.
-  `#1787 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1787>`__ Record the standard policy enrichments the user turned off, so types published later reach a saved policy.
-  `#1811 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1811>`__ Write the events, raw events and findings data streams with asynchronous translog durability, which can lose up to 5 seconds of acknowledged events if a node crashes.
-  `#689 <https://github.com/wazuh/wazuh-indexer-plugins/issues/689>`__ Remove the alerts and archives index templates.
-  `#1063 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1063>`__ Remove the vulnerability scanner reference field.


Security analytics
~~~~~~~~~~~~~~~~~~

-  `#1 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/1>`__ Initialize ``wazuh-indexer-security-analytics`` repository.
-  `#103 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/103>`__ Compatibility with OpenSearch 3.6.0.
-  `#112 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/112>`__ `#1029 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1029>`__ `#1356 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1356>`__ `#1403 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1403>`__ Add standard threat detectors, created and configured from CTI for every Wazuh integration.
-  `#37 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/37>`__ `#812 <https://github.com/wazuh/wazuh-indexer-plugins/issues/812>`__ `#39 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/39>`__ `#117 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/117>`__ Add lifecycle spaces (``draft``, ``test``, ``custom``, ``standard``) for rules and integrations.
-  `#57 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/57>`__ `#72 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/72>`__ `#1121 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1121>`__ `#214 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/214>`__ `#1208 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1208>`__ Add enriched, WCS-compliant findings to the ``wazuh-findings-v5-<category>`` data streams.
-  `#181 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/181>`__ Add dynamic rule fields in findings.
-  `#1220 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1220>`__ `#1334 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1334>`__ Add findings case management.
-  `#56 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/56>`__ Add rule testing capabilities in logtest.
-  `#47 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/47>`__ Add WCS validation for Sigma rule fields.
-  `#173 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/173>`__ Add the Sigma ``exists`` modifier.
-  `#832 <https://github.com/wazuh/wazuh-indexer-plugins/issues/832>`__ Add the ``unclassified`` log category.
-  `#111 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/111>`__ `#1276 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1276>`__ `#1420 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1420>`__ Add settings to limit the number of detectors and the rules per detector.
-  `#244 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/244>`__ `#1683 <https://github.com/wazuh/wazuh-indexer/issues/1683>`__ Add settings to tune findings enrichment and correlation under load.
-  `#1531 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1531>`__ Add a log entry when a threat detector is enabled or disabled.
-  `#208 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/208>`__ Restrict threat detector data sources to ``wazuh-events-v5*``.
-  `#1214 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1214>`__ Change the ``rule`` field of the rules indices from ``nested`` to ``object``.
-  `#219 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/219>`__ Remove the Threat Intelligence (IOC) feature, its REST endpoints and settings.
-  `#38 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/38>`__ Remove the rule and log type management REST endpoints.


Notifications
~~~~~~~~~~~~~

-  `#2 <https://github.com/wazuh/wazuh-indexer-notifications/issues/2>`__ Initialize ``wazuh-indexer-notifications`` repository.
-  `#6 <https://github.com/wazuh/wazuh-indexer-notifications/issues/6>`__ `#41 <https://github.com/wazuh/wazuh-indexer-notifications/issues/41>`__ `#101 <https://github.com/wazuh/wazuh-indexer-notifications/issues/101>`__ Add the Active Response notification channel.
-  `#45 <https://github.com/wazuh/wazuh-indexer-notifications/issues/45>`__ Create default notification channels on startup.
-  `#1276 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1276>`__ `#1420 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1420>`__ Add settings to limit notification configurations, groups, senders and active responses.
-  `#1853 <https://github.com/wazuh/wazuh-indexer/issues/1853>`__ Block webhook channels from reaching loopback, private and cloud-metadata addresses by default.


Alerting
~~~~~~~~

-  `#1 <https://github.com/wazuh/wazuh-indexer-alerting/issues/1>`__ Initialize ``wazuh-indexer-alerting`` repository.
-  `#4 <https://github.com/wazuh/wazuh-indexer-alerting/issues/4>`__ Compatibility with OpenSearch 3.6.0.
-  `#8 <https://github.com/wazuh/wazuh-indexer-alerting/issues/8>`__ Add a dedicated active response monitor type.
-  `#1276 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1276>`__ `#1420 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1420>`__ Add a configurable limit on the number of monitors (``plugins.alerting.monitor.max_monitors``).
-  `#1274 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1274>`__ Disable alert history, finding history and comments by default.
-  `#1683 <https://github.com/wazuh/wazuh-indexer/issues/1683>`__ Improve doc-level monitor performance by not forcing a findings index refresh per batch.
-  `#7 <https://github.com/wazuh/wazuh-indexer-alerting/issues/7>`__ Reduce log noise from monitor creation and from queries over unmapped fields.


Reporting
~~~~~~~~~

-  `#1 <https://github.com/wazuh/wazuh-indexer-reporting/issues/1>`__ `#999 <https://github.com/wazuh/wazuh-indexer/issues/999>`__ Initialize ``wazuh-indexer-reporting`` repository.
-  `#140 <https://github.com/wazuh/wazuh-indexer-reporting/issues/140>`__ Compatibility with OpenSearch 3.6.0.
-  `#62 <https://github.com/wazuh/wazuh-indexer-reporting/issues/62>`__ Add email notifications for scheduled and on-demand reports.
-  `#1276 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1276>`__ `#1420 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1420>`__ Add a setting to limit the number of report definitions.
-  `#1 <https://github.com/wazuh/wazuh-indexer-security/issues/1>`__ Extend the ``wazuh-indexer-security`` plugin instead of ``opensearch-security``.


Common utils
~~~~~~~~~~~~

-  `#1 <https://github.com/wazuh/wazuh-indexer-common-utils/issues/1>`__ Initialize ``wazuh-indexer-common-utils`` repository.
-  `#15 <https://github.com/wazuh/wazuh-indexer-common-utils/issues/15>`__ Compatibility with OpenSearch 3.6.0.
-  `#2 <https://github.com/wazuh/wazuh-indexer-common-utils/issues/2>`__ Add the active response notification channel type.
-  `#8 <https://github.com/wazuh/wazuh-indexer-alerting/issues/8>`__ Add a dedicated monitor type for active response.
-  `#1589 <https://github.com/wazuh/wazuh-indexer/issues/1589>`__ Add an ``internalCaller`` flag to monitor index requests.
-  `#285 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/285>`__ `#1529 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1529>`__ Allow ``keyword`` and ``match_only_text`` fields in custom query index mappings.
-  `#181 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/181>`__ Allow ``{{ field }}`` placeholders in doc-level query tags.


Security
~~~~~~~~

-  `#1 <https://github.com/wazuh/wazuh-indexer-security/issues/1>`__ Initialize ``wazuh-indexer-security`` repository.
-  `#2191 <https://github.com/wazuh/wazuh-indexer/issues/2191>`__ Add an optional dashboard session timeout, ``session_ttl``, to the dynamic dashboard configuration (``config.dynamic.kibana``), set with the tenancy configuration API and returned by ``dashboardsinfo``.
-  `#4 <https://github.com/wazuh/wazuh-indexer-security/issues/4>`__ Read the security configuration from ``wazuh-indexer-security/`` instead of ``opensearch-security/``.


Wazuh dashboard
^^^^^^^^^^^^^^^

-  `#7532 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7532>`__ Added the health check service and app.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Added manager host configuration to the default configuration file.
-  `#8550 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8550>`__ Added version, revision, and stage to the Wazuh build metadata.
-  `#1434 <https://github.com/wazuh/wazuh-dashboard/issues/1434>`__ Made the Discover CSV download row limit configurable via the ``reports.csv.maxRows`` setting.
-  `#1480 <https://github.com/wazuh/wazuh-dashboard/issues/1480>`__ Added automatic generation and storage of the AI assistant encryption key on first install.
-  `#9199 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9199>`__ Added the About page as a platform plugin, moved from the Wazuh dashboard plugins.
-  `#9199 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9199>`__ Added the ``opensearchDashboards.branding.applicationVersion``, ``opensearchDashboards.branding.helpMenuLinks`` and ``about.communityLinks`` settings to override the displayed version, help menu links and About page community links.
-  `#9173 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9173>`__ Added support for health check tasks to report their own result status.
-  `#1594 <https://github.com/wazuh/wazuh-dashboard/issues/1594>`__ Added the issuance of the dashboard TLS certificates on a fresh install, from the dashboard CA in ``/etc/wazuh-dashboard/ca``, minting it when none exists.
-  `#9283 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9283>`__ Added a skip to main content link before the header for keyboard users.
-  `#9457 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9457>`__ Added an introduction to the health check page, and the plugins can register a title, a description and a fix for each check.
-  `#798 <https://github.com/wazuh/wazuh-dashboard/issues/798>`__ Changed the location of the ``wazuh-dashboard`` service to match the other Wazuh components.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Changed the default value of the ``metaFields`` and ``timepicker:timeDefaults`` settings.
-  `#8473 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8473>`__ Excluded Wazuh dashboards and visualizations listing.
-  `#1329 <https://github.com/wazuh/wazuh-dashboard/issues/1329>`__ Changed the log level of the cross compatibility service on start.
-  `#8979 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8979>`__ Changed the sidecar flyout to displace open flyouts instead of covering them.
-  `#8989 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8989>`__ Changed the sidecar resizable button emphasis styles to trigger on ``:active`` instead of ``:focus``.
-  `#9173 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9173>`__ Changed health check tasks to require returning a task result instead of an arbitrary value.
-  `#1594 <https://github.com/wazuh/wazuh-dashboard/issues/1594>`__ Changed the packages to resolve the ``kibanaserver`` and ``wazuh-internal-client`` passwords into the keystore instead of shipping default values.
-  `#1594 <https://github.com/wazuh/wazuh-dashboard/issues/1594>`__ Changed the packages to install ``/usr/share/wazuh-dashboard`` as ``root:root`` and ``/etc/default/wazuh-dashboard`` as ``root:wazuh-dashboard``.
-  `#1637 <https://github.com/wazuh/wazuh-dashboard/issues/1637>`__ `#1796 <https://github.com/wazuh/wazuh-dashboard/issues/1796>`__ Changed the package install to end with the dashboard URL, the login user and the start command, to list first every missing password and CA and where to copy it from, and to print the certificate detail only with ``WAZUH_DASHBOARD_VERBOSE=1``.
-  `#9300 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9300>`__ Changed the Server API user of the default host from ``wazuh-wui`` to ``wazuh-internal-client``, following its rename in the Wazuh manager.
-  `#1630 <https://github.com/wazuh/wazuh-dashboard/issues/1630>`__ Changed the production build to compress and mangle the browser bundles, reducing the JavaScript the browser downloads by about a quarter.
-  `#1665 <https://github.com/wazuh/wazuh-dashboard/issues/1665>`__ Changed the credential resolver to run on the bundled Node, read the peers' ``export/`` directories and its own ``local.env`` instead of ``/etc/wazuh``, and mint its own CA in ``/etc/wazuh-dashboard/ca``.
-  `#1666 <https://github.com/wazuh/wazuh-dashboard/issues/1666>`__ Changed the packages to install ``/etc/wazuh-dashboard`` as ``root:wazuh-dashboard``, so the service reads its configuration, keystore and certificates through its group and cannot modify them.
-  `#1669 <https://github.com/wazuh/wazuh-dashboard/issues/1669>`__ Changed the package removal to clean up only ``/etc/wazuh-dashboard`` and never touch ``/etc/wazuh``.
-  `#1667 <https://github.com/wazuh/wazuh-dashboard/issues/1667>`__ Changed the service to bind port 443 with a capability granted by its systemd unit instead of one set on ``node``, dropping ``libcap2-bin`` and ``libcap``.
-  `#1668 <https://github.com/wazuh/wazuh-dashboard/issues/1668>`__ Changed the packages to declare only ``passwd`` (DEB) and ``/bin/sh`` with the account tools (RPM), and their scripts and the service launcher to no longer call ``grep``, ``sed``, ``cut``, ``xargs`` or ``ps``.
-  `#1752 <https://github.com/wazuh/wazuh-dashboard/issues/1752>`__ `#1779 <https://github.com/wazuh/wazuh-dashboard/issues/1779>`__ Changed the bundled Node.js runtime from ``22.22.0`` to ``22.23.4`` to fix the October 2026 Node.js security vulnerabilities.
-  `#1770 <https://github.com/wazuh/wazuh-dashboard/issues/1770>`__ Changed the ``axios`` dependency from ``1.13.5`` to ``1.18.1``, removing the unused ``wait-on`` dependency.
-  `#1816 <https://github.com/wazuh/wazuh-dashboard/issues/1816>`__ Aligned the ``dompurify``, ``@hapi/wreck``, ``qs``, ``tmp``, ``fast-uri``, ``ip-address``, ``hono``, ``@hono/node-server`` and ``basic-ftp`` dependency versions with 4.x.
-  `#699 <https://github.com/wazuh/wazuh-dashboard/issues/699>`__ Removed creation of ``/usr/lib/.build-id/*`` links to prevent conflicts when installing Wazuh Dashboard alongside OpenSearch Dashboards on the same system.
-  `#1381 <https://github.com/wazuh/wazuh-dashboard/issues/1381>`__ Removed the Anomaly Detection plugin from the default Wazuh dashboard package.

Plugins
~~~~~~~

-  `#7680 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7680>`__ Added prompts to some views related to problems with the Server API and the alerts index pattern.
-  `#7741 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7741>`__ `#8213 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8213>`__ Added "Not applicable" status to the SCA ``CheckResult`` enum, with corresponding color mapping (``#B9A888``).

   .. Corrected from the upstream changelog: #8214 (for #8213) hid the Sample Data app and disabled its endpoints before 5.0.0-rc1, so the entry no longer lists the sample data.

-  `#7920 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7920>`__ Added the default ``wazuh-events-v5*`` index pattern.
-  `#8002 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8002>`__ Added SSL certificate support for Wazuh API connections, allowing the dashboard to use client certificates and CA certificate validation when connecting to Wazuh Manager APIs configured with custom SSL certificates. The ``verify_ca`` value is automatically calculated based on whether certificate paths (``key``, ``cert``, ``ca``) are configured.
-  `#8002 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8002>`__ Added "Verify CA" column in the API Connections table to display whether CA certificate verification is enabled for each API host. The value is automatically determined based on certificate configuration.
-  `#1086 <https://github.com/wazuh/wazuh-dashboard/issues/1086>`__ Added ``server-api:run-as`` health check to warn when ``allow_run_as`` is disabled for configured API hosts.

   .. Corrected from the upstream changelog: the health check wazuh-dashboard-plugins#8050 adds is named server-api:run-as, not server-api:run_as.

-  `#8203 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8203>`__ Added Indexer management **Settings**.
-  `#8229 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8229>`__ Added ``wazuh-findings-v5*`` index patterns.
-  `#8263 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8263>`__ Added ``policy.name``, ``policy.description``, ``policy.file`` and ``event.outcome`` columns to the Configuration Assessment Findings table.
-  `#8246 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8246>`__ Added ``wazuh-states-fim*`` index pattern.

   .. Corrected from the upstream changelog: the index pattern #8248 adds is wazuh-states-fim*, not wazuh-state-fim*.

-  `#8272 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8272>`__ Added Indexer configuration UI section in **Server Management** > **Settings**.
-  `#8275 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8275>`__ Added CMMC regulatory compliance module.
-  `#8276 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8276>`__ Added FedRAMP regulatory compliance module.
-  `#8277 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8277>`__ Added ISO 27001 regulatory compliance module.
-  `#8278 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8278>`__ Added NIS2 regulatory compliance module.
-  `#8279 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8279>`__ Added NIST 800-171 regulatory compliance module.
-  `#213 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/213>`__ Added ``wazuh-threatintel-enrichments*`` index patterns.
-  `#8391 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8391>`__ Added a Refresh button to the suggested filters search bar.
-  `#8401 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8401>`__ Added the ability to generate a PDF report in the Vulnerabilities dashboard.
-  `#8428 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8428>`__ Added the ``wazuh-metrics-normalization*`` index pattern.
-  `#8428 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8428>`__ Added the Normalization tab and dashboard in **Server management** > **Statistics**.
-  `#8556 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8556>`__ Added the Case Management tab to the Findings document details flyout.
-  `#8557 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8557>`__ Created the case management app.
-  `#8609 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8609>`__ Added visualizations to **Vulnerability Detection** > **Inventory**.
-  `#8595 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8595>`__ Added the Incident Response app.
-  `#342 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/342>`__ Added the ``wazuh.disabledSettings`` configuration to hide specific settings in the Indexer Settings UI.
-  `#8718 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8718>`__ Expanded the case management form with title, description, severity, priority and TLP fields, comments that can be added or edited individually, and a confirmation dialog before discarding unsaved changes.
-  `#8768 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8768>`__ `#9170 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9170>`__ Added queue usage in bytes and agent cache visualizations to **Server management** > **Statistics**.

   .. Corrected from the upstream changelog: #9170 removed the Comms tab from Server management > Statistics, so the entry no longer lists the relabeled Comms "Queue usage" Y-axis.

-  `#8789 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8789>`__ Added the Wazuh AI Assistant plugin.
-  `#8846 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8846>`__ `#8213 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8213>`__ Added the ``wazuh-agent-stats`` index pattern.

   .. Corrected from the upstream changelog: #8214 (for #8213) hid the Sample Data app and disabled its endpoints before 5.0.0-rc1, so the entry no longer lists the sample data.

-  `#8856 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8856>`__ Added a success notification when an agent upgrade completes in Agent management > Summary, based on polling the agent's reported version instead of the removed upgrade task tracking.
-  `#8961 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8961>`__ Added the ``dispatched`` and ``failed`` task counters to the agent Stats tab.
-  `#9067 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9067>`__ Added a ``wazuh_ai_assistant.settingsReadOnly`` configuration key to lock AI Assistant settings and providers to their current configuration, rejecting write requests regardless of the caller's own indexer permissions.
-  `#9020 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9020>`__ Added a "Scan vulnerabilities" action to request an on-demand vulnerability scan for one or multiple agents from the agents table.
-  `#9061 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9061>`__ Added the HTTPS, legacy, and agents settings sections to **Server management** > **Settings** > **Global configuration** > **Remote**.
-  `#9103 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9103>`__ Added an SSL verification switch to the **Deploy new agent** wizard's optional settings, so the generated enrollment command can explicitly opt out of TLS verification.
-  `#9145 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9145>`__ Added an enrollment token step to the **Deploy new agent** wizard: the server mints the token for the typed address, with an optional lifetime, number of enrollments and description, or the operator reuses a token kept from an earlier deployment, and the generated command installs the agent with ``WAZUH_ENROLLMENT_TOKEN``.
-  `#9145 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9145>`__ Folded the **Deploy new agent** wizard's optional inputs behind a **View advanced options** link in the **Server address** and **Enrollment token** steps, so the default path is the address plus one click to generate a token.
-  `#9145 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9145>`__ Added an **Enrollment tokens** app to ``Agents management``, listing the tokens the server has minted and letting them be created, revoked and purged.
-  `#9110 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9110>`__ Redesigned ``Server management`` > ``Configuration`` and the agent ``Configuration`` tab: every setting is now shown directly, grouped by category and subsection, instead of behind a click-through overview; a search box filters this same view in place by name, category, description, or value.
-  `#9193 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9193>`__ Added an **Add new group** action to the **Deploy new agent** wizard's group selector, sharing the popover of ``Agents management`` > ``Groups``, and selecting the created group for the enrollment command.
-  `#9173 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9173>`__ Added a ``server-api:certificate-validity`` health check that warns when a manager node's listener or CA certificates approach expiry, and reports an error once they are about to expire, have expired, or the CA bundle no longer lets an agent validate the certificate the listener serves.
-  `#9380 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9380>`__ Added structured rendering (lists and code blocks with a copy button) of the remediation in the ``Configuration Assessment`` > ``Inventory`` check details.
-  `#9350 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9350>`__ Added an **About Configuration Assessment** flyout and info tooltips for Passed, Failed, Not applicable and Score, and unified the feature name as "Configuration Assessment".
-  `#9357 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9357>`__ Added case-insensitive search anywhere in the value to the filter selectors of the module dashboards, such as **Check** in ``Configuration Assessment`` > ``Inventory``.
-  `#9362 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9362>`__ Added a description for each case status and TLP level in the **Case** tab of the finding details flyout.
-  `#9422 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9422>`__ Added an **About Security** flyout to ``Server management`` > ``Security`` that explains the sections and warns that restricting a user to an agent or group of agents also needs indexer document-level security on ``wazuh.agent.groups`` in the indices with agent data.
-  `#9431 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9431>`__ Added an empty state and an **About Malware Detection** flyout that explain what Malware Detection checks and how to start, plus info tooltips for IOCs, feed types and enrichments on the Home card and the dashboard panels.
-  `#9444 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9444>`__ Added a **Findings** tab to ``IT Hygiene`` that lists the IT hygiene findings (items created, deleted or modified) with the endpoint and the time they were detected.
-  `#9439 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9439>`__ Explained the agent ``Configuration`` > ``Commands`` section in plain words, and its empty state now says how to add a command, with links to the agent's group and the command monitoring guide.
-  `#9440 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9440>`__ `#8213 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8213>`__ Added an **About Incident Response** flyout that explains active responses and the location and type terms and links to create one.

   .. Corrected from the upstream changelog: #8214 (for #8213) hid the Sample Data app and disabled its endpoints before 5.0.0-rc1, so the entry no longer lists the sample data.

-  `#9443 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9443>`__ Added an **About IT Hygiene** flyout, titles for all the dashboard panels, and a link to the System inventory documentation in the Help menu.
-  `#9437 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9437>`__ Added an **About File Integrity Monitoring** flyout and a Help menu link to its documentation to ``File Integrity Monitoring``, empty states that list the monitored directories and how to add more, and renamed the ``mtime`` column to "Last modified" and the home card count to "Monitored files fleet-wide".
-  `#9531 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9531>`__ Added an **About centralized configuration** flyout to the group ``agent.conf`` editor in ``Agent management`` > ``Groups``, with a short guide and a link to the centralized configuration documentation.
-  `#9526 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9526>`__ Added **About** flyouts and Help menu documentation links to the modules that lacked them, sharing the same sections: overview, terms, indices read by each tab and how to start; unified the no-results empty state, with a text per module.
-  `#9528 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9528>`__ Added an **Unclassified events** visualization to ``Server management`` > ``Statistics`` > ``Normalization`` > ``Global`` with the total of unclassified events across all spaces.
-  `#9529 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9529>`__ Added the ``vulnerability.scanner.condition`` column to the default columns of the Vulnerability Detection Inventory table.
-  `#9530 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9530>`__ Added suggestions to the **Address** field of **Enrollment tokens > Create token**: the names in the listener certificate of every manager node, while any other address can still be typed.
-  `#9679 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9679>`__ Added to **Enrollment tokens > Create token** and to the **Server address** step of **Deploy new agent** a warning when the address is not in the listener certificate (wildcard names included, offered as pattern chips), and a **Remember address, port, and path prefix** switch to **Create token** that saves the ``enrollment.*`` settings.
-  `#9447 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9447>`__ Explained each agent status in the ``Agents management`` > ``Summary`` chart and next to each agent status, and explained on ``Agents management`` > ``Groups`` that a group's agents receive its ``agent.conf`` and files.
-  `#9445 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9445>`__ Added a **Download CSV** button to the ``IT Hygiene`` inventory tabs that downloads the full table with the endpoint and the date of each item, named exported CSV files after their content with a download confirmation, and folded the module tab buttons into a menu when they do not fit.
-  `#9589 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9589>`__ Added the **CTI Explorer** app in **Threat intelligence**: check a domain, URL, IP address, host:port, file hash or CVE id against the CTI catalogs, and browse the indicators of compromise and the vulnerability records that the CTI feed delivers.
-  `#9457 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9457>`__ Added a plain title, a description and what to do when it fails to each check in ``Dashboard management`` > ``Health Check``.
-  `#9610 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9610>`__ Added **Edit group configuration** shortcuts and a note on where the read-only settings are changed to the agent's **Configuration** page.
-  `#1732 <https://github.com/wazuh/wazuh-dashboard/issues/1732>`__ Added the ``security-auditlogs*`` index pattern to read the indexer security audit events in Discover.
-  `#9611 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9611>`__ Added a warning to ``Agents management`` > ``Groups`` > ``Edit group configuration``: the agents ignore remote commands unless they are enabled in their ``local_internal_options.conf``.
-  `#9459 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9459>`__ Explained in ``Regulatory Compliance`` that the requirement counts are findings that support compliance but do not establish it, named the requirements next to their numbers in the dashboard charts, gave the ``Findings`` columns readable names, and said what produces findings when there are none.
-  `#9458 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9458>`__ Added a **Generate report** button to the ``Regulatory Compliance`` framework dashboards.
-  `#9644 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9644>`__ Added a ``saved-objects:missing-fields`` health check and a **Missing fields** badge on dashboard panels that name the fields a visualization or saved search uses that its index pattern does not have.
-  `#9636 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9636>`__ Added the environment details, a plan comparison and a **Manage in Wazuh Console** button to the **CTI feed** > **Subscription** card, each feed's content, sync progress and retries to **Feed sync**, and number formatting from the advanced settings to **CTI feed** and **CTI Explorer**.
-  `#9643 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9643>`__ Added a warning when the dashboard connects to the server API without verifying its certificate: **Verify CA** in ``Dashboard management`` > ``Server API`` shows **Off** for each host without ``ca`` or on HTTP.
-  `#9742 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9742>`__ Added an **Others** item to the MITRE ATT&CK techniques list that counts the findings of the selected tactics with none of the listed techniques, and a flyout that lists their technique IDs.
-  `#9677 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9677>`__ Renamed the ``wazuh.updates.disabled`` setting to ``check_updates.enabled`` ("Check for updates", default off) so that the switch describes what it does.
-  `#9354 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9354>`__ Explained the States and Findings data sources in the About Configuration Assessment flyout, clarifying why the Findings tab can be empty.
-  `#9199 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9199>`__ Moved the About page (app version and community links) into a new ``opensearch_dashboards.yml``-configurable plugin in ``wazuh-dashboard``, and made the top-right help menu's version and links configurable the same way.
-  `#9053 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9053>`__ Adapted the agent Communication view and the Deploy new agent wizard to the unified agent ``<endpoint>``: the view renders the single reported endpoint instead of the ``address``/``port`` table, and the wizard collects the address, port, and path prefix separately and generates ``WAZUH_MANAGER_ENDPOINT``. Removed the ``WAZUH_PROTOCOL`` parameter.
-  `#8641 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8641>`__ Reduced peak resource usage during plugin startup by processing index-pattern initialization tasks in small batches instead of all at once.
-  `#1090 <https://github.com/wazuh/wazuh-dashboard/issues/1090>`__ Changed default index pattern settings key from ``defaultIndex`` to ``wazuh-events-v5*``.
-  `#7688 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7688>`__ Set cluster mode as the default for all Wazuh installations, including single-node deployments, and updated RBAC permissions to ``cluster:*`` actions.
-  `#7578 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7578>`__ `#7728 <https://github.com/wazuh/wazuh-dashboard-plugins/pull/7728>`__ `#8213 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8213>`__ Reworked SCA module visualizations, added global detail for all agents without pinning, and replaced the ``/sca`` endpoint with the ``wazuh-states-sca*`` index pattern.

   .. Corrected from the upstream changelog: #7728 renamed the wazuh-states-sca-* index pattern to wazuh-states-sca* before 5.0.0-rc1, so the entry names the new pattern, and #8214 (for #8213) hid the Sample Data app and disabled its endpoints before 5.0.0-rc1, so it no longer lists the sample data section.

-  `#7601 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7601>`__ `#8213 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8213>`__ Split the FIM registry inventory into two index patterns.

   .. Corrected from the upstream changelog: #8214 (for #8213) hid the Sample Data app and disabled its endpoints before 5.0.0-rc1, so the entry no longer lists the sample data.

-  `#7610 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7610>`__ Reworked the health check.
-  `#7610 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7610>`__ Reworked several view components to use data sources.
-  `#7740 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7740>`__ Fixed date and more format errors.
-  `#7808 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7808>`__ `#8250 <https://github.com/wazuh/wazuh-dashboard-plugins/pull/8250>`__ Upgraded the ``brace-expansion`` dependency.

   .. Corrected from the upstream changelog: #8250 and later dependency updates raised brace-expansion past 1.1.12 and 2.0.2 during the 5.0.0 cycle, so the entry no longer names versions.

-  `#7808 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7808>`__ Upgraded the ``tar-fs`` dependency to version ``2.1.4``.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Migrated ``wazuh.yml`` settings to ``opensearch_dashboards.yml`` and advanced settings.
-  `#9678 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9678>`__ Grouped the plugin settings in **Advanced settings**: enrollment and request timeout under **Server management**, ``reports.csv.maxRows`` under **Reporting**.
-  `#7895 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7895>`__ Reworked the **Generate report** button.
-  `#7815 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7815>`__ Changed the dashboard renderer to use saved objects.
-  `#7925 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7925>`__ Changed the ``rule.groups`` filter to ``wazuh.integration.decoders``.
-  `#7965 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7965>`__ Applied the new home page navigation style to all dashboards.
-  `#8059 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8059>`__ Updated Office 365 dashboards to use new index pattern.
-  `#8058 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8058>`__ Updated GitHub dashboards to use new index pattern.
-  `#8044 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8044>`__ Updated File Integrity Monitoring dashboards to use new index pattern.
-  `#8054 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8054>`__ Updated Google Cloud dashboard to use new index pattern.
-  `#8055 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8055>`__ Updated Amazon web services dashboard to use new index pattern.
-  `#8056 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8056>`__ Updated Microsoft Graph API dashboard to use new index pattern.
-  `#8042 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8042>`__ Updated the Threat Hunting dashboard with the new index pattern definition.
-  `#8123 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8123>`__ `#9666 <https://github.com/wazuh/wazuh-dashboard-plugins/pull/9666>`__ Upgraded the ``axios`` dependency to ``1.18.1``.

   .. Corrected from the upstream changelog: #9666 raised the axios pin from 1.15.2 to 1.18.1 after 5.0.0-rc2, so the entry names the version that ships.

-  `#8123 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8123>`__ Upgraded loglovel to 1.9.2.
-  `#8057 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8057>`__ Updated Docker module under Cloud Security, with new index pattern definition.
-  `#8134 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8134>`__ Changed Ossec references to wazuh-manager.
-  `#1118 <https://github.com/wazuh/wazuh-dashboard/issues/1118>`__ Changed default Dev Tools request from deprecated ``GET /manager/info`` to ``GET /cluster/<NODE_NAME>/info``.
-  `#8120 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8120>`__ Upgraded ESLint from version 8 to version 10 and migrated configuration from legacy ``.eslintrc.json`` to the new flat config format (``eslint.config.mjs``).
-  `#8138 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8138>`__ Updated Malware Detection dashboard with new index pattern definition.
-  `#8170 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8170>`__ Removed Manager UUID from Server APIs table and added Cluster UUID on About page.
-  `#8139 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8139>`__ Updated Security Operations dashboards with new index pattern definition.
-  `#8223 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8223>`__ `#9170 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9170>`__ Changed the monitoring and statistics index patterns to ``wazuh-metrics-agents*`` and ``wazuh-metrics-comms-v4*``.

   .. Corrected from the upstream changelog: #9170 removed the Comms tab from Server management > Statistics, where the note that Comms metrics only refer to 4.x agents was shown, so the entry no longer lists it.

-  `#8227 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8227>`__ Renamed the **Events** tab to **Findings**.
-  `#8226 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8226>`__ Replaced the broken visualization in Configuration Assessment.
-  `#8225 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8225>`__ Swapped menu positions of Vulnerability detection and MITRE ATT&CK.
-  `#8219 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8219>`__ Removed the Cluster app and relocated some panels to the Status app.
-  `#8234 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8234>`__ Changed the default value of ``wazuh.updates.disabled`` from ``false`` to ``true``.
-  `#8228 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8228>`__ Centralized regulatory compliance modules (PCI DSS, GDPR, HIPAA, NIST 800-53, and TSC) into a single "Regulatory Compliance" application.
-  `#8261 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8261>`__ Updated Vulnerability Detection Discover tab filters, and inventory columns.
-  `#8268 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8268>`__ Changed FIM table columns and index source in the agent view.
-  `#8305 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8305>`__ Changed index pattern usage in MITRE ATT&CK and Compliance panels in the agent overview.
-  `#8274 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8274>`__ Updated Threat Hunting dashboard with new index pattern definition.
-  `#8272 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8272>`__ Changed Cluster and Logging configuration sections in **Server Management** > **Settings** to use the full node configuration endpoint.
-  `#8284 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8284>`__ Changed the last alerts home KPIs title to **Findings**.
-  `#8312 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8312>`__ Changed IT Hygiene memory visualization.
-  `#8316 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8316>`__ Reduced the requests done to get the index pattern to use in some views.
-  `#8319 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8319>`__ Changed default columns in Configuration assessment.
-  `#8348 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8348>`__ Set the downloaded local agent package name to match the remote one.
-  `#8550 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8550>`__ Updated agent install and download commands to use the release stage for package naming.
-  `#8416 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8416>`__ Changed FIM findings default columns.
-  `#8344 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8344>`__ Allowed only one server API configuration per indexer.
-  `#8341 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8341>`__ Updated the OS icon source field in the Endpoints summary table to display Linux agent icons.
-  `#8159 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8159>`__ Reworked the Statistics dashboard.
-  `#8494 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8494>`__ Updated the breadcrumb label in **Agents management** > **Summary**.
-  `#8548 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8548>`__ Reworked the FIM overview and agent tab.
-  `#8560 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8560>`__ Updated MITRE ATT&CK dashboards to use techniques, subtechniques and tactics names.
-  `#8613 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8613>`__ Condensed the setting labels and added info tooltips in the registration service configuration view.
-  `#8696 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8696>`__ Adapted management of daemons status to the new API response schema.
-  `#1434 <https://github.com/wazuh/wazuh-dashboard/issues/1434>`__ Enhanced the description of the ``reports.csv.maxRows`` setting.
-  `#8760 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8760>`__ Reworked the Home page overview with more platform metrics.
-  `#8806 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8806>`__ Changed the Users form password validation to require a minimum of 12 characters, matching the manager RBAC policy.
-  `#8846 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8846>`__ Changed the endpoint stats view to read the agent statistics from the ``wazuh-agent-stats`` index instead of the removed server API endpoints.
-  `#8851 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8851>`__ Agent configuration reads from ``wazuh-agent-config``, replaces client buffer with batch settings, says when the agent last reported, prompts when it never reported, and matches the report by the selected cluster so an agent with the same ID in another cluster can no longer shadow it.
-  `#9042 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9042>`__ Improved the AI assistant explanatory answers: event substance (rule descriptions, command lines, vulnerability descriptions, integration category) now reaches the model, empty-result turns return written answers instead of canned copy, the final-answer instruction survives system-message hoisting, the 13 ``wazuh-states-*`` surfaces are queryable and discoverable, agent names resolve for id-only tools, and resolver ambiguity errors are scrubbed under privacy mode.
-  `#9040 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9040>`__ Changed the agent Office 365 and GitHub Overview configuration panels to read the agent's reported configuration from the ``wazuh-agent-config*`` index pattern instead of the Server API, telling apart the not reported, not configured, and read failed states, linking to the module documentation, and reporting an enabled GitHub module as enabled.
-  `#9074 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9074>`__ Changed the case management comment header to always show the creation date, with the edit date now shown in a tooltip on an italic "Edited" label.
-  `#9090 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9090>`__ Changed the Home page's Top 5 techniques bar chart links to open MITRE ATT&CK Findings filtered by the selected technique, instead of the Intelligence tab.
-  `#9089 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9089>`__ Changed the Home MITRE ATT&CK top tactics chart links to open the MITRE ATT&CK Framework tab filtered by the clicked tactic, instead of the Intelligence tab.
-  `#9092 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9092>`__ `#9094 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9094>`__ Changed the Global Configuration agents settings to read ``agents_disconnection_time`` from the node configuration instead of the deprecated ``monitor`` component, showing the configured value with its time unit.

   .. Corrected from the upstream changelog: #9098 (for #9094) removed agents_disconnection_alert_time from the Global Configuration agents settings before 5.0.0-rc1, so the entry no longer lists it.

-  `#9094 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9094>`__ Adapted the manager configuration views to the native JSON types the manager now returns for its configuration sections (booleans, objects and arrays instead of the legacy string dialect).
-  `#9107 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9107>`__ Added a description under the Users, Roles, Policies and Roles mapping tabs of ``Server management`` > ``Security`` clarifying they manage the manager API's accounts.
-  `#9109 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9109>`__ Replaced the group Manage agents legacy shuttle with a single searchable table where checking a row stages it for adding or removing.
-  `#9148 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9148>`__ Changed the shared API table's Refresh and Export formatted buttons to show a loading/disabled state tied to the request in flight.
-  `#9183 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9183>`__ Changed the agent view to show which applications are pinned, why one can not be pinned, and as many shortcuts as fit in the header.
-  `#9182 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9182>`__ Updated the regulatory compliance requirement definitions of every framework.
-  `#9741 <https://github.com/wazuh/wazuh-dashboard-plugins/pull/9741>`__ Updated the regulatory compliance requirement definitions to catalog 1.1.0, adding the 49 NIS2 implementing regulation requirements.
-  `#9173 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9173>`__ Changed the health check tasks to report their own result status, so a check can report a warning without failing; the default notification channels check now reports a warning when some channel is missing instead of passing silently.
-  `#9202 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9202>`__ Changed the Wazuh plugins to use a single documented i18n message-id convention, translate the remaining ``wazuh-core`` and ``wazuh-check-updates`` UI strings, and remove the English translation catalogs that overrode the source text.
-  `#9220 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9220>`__ Changed the policy details in the ``Server management`` > ``Security`` > Roles edition flyout to list the actions and resources one per line.
-  `#9300 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9300>`__ Changed the default Server API user from ``wazuh-wui`` to ``wazuh-internal-client``, following its rename in the Wazuh manager.
-  `#9358 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9358>`__ Changed the "Top 5 checks" panel of the Configuration Assessment dashboard to count only failed checks and renamed it "Top 5 failed checks".
-  `#9356 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9356>`__ Moved the agent Configuration Assessment settings out of Policy monitoring into their own section.
-  `#9402 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9402>`__ Renamed the "Registration Service" settings category in ``Server management`` > ``Settings`` to "Agents Registration Service".
-  `#9388 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9388>`__ Changed Enrollment tokens to show how many agents enrolled with a token that has no enrollment limit: the Uses column and the token details show the count, as ``3 / Unlimited``.
-  `#9411 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9411>`__ `#8213 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8213>`__ Adapted IT Hygiene > System to the new ``host.os`` fields of the system inventory: ``host.os.kernel`` is a keyword, ``host.os.display_version`` replaces ``host.os.distribution.release`` and ``host.os.full`` is always filled.

   .. Corrected from the upstream changelog: #8214 (for #8213) hid the Sample Data app and disabled its endpoints before 5.0.0-rc1, so the entry no longer lists the sample data.

-  `#9363 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9363>`__ Changed the case creation form to prefill the title with the finding rule title instead of ``Case_<document _id>``.
-  `#9434 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9434>`__ Changed the Home "Agents by status" panel to show the missing agent permissions instead of "This instance has no agents registered".
-  `#9433 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9433>`__ Changed the ``Server management`` > ``Security`` menu entry to ``Wazuh API access``, explained run as and role mapping in place, and linked it to ``Users and data access``.
-  `#9523 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9523>`__ Adapted the dashboard to ``@timestamp`` mapped as ``date_nanos``: findings and events sort in the right order across old and new indices, and the MITRE ATT&CK and regulatory compliance flyouts and the CSV export show nanoseconds.
-  `#9442 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9442>`__ Changed the Threat Hunting empty state to name the pinned agent when it filters every result out, and added an Unpin agent action.
-  `#9446 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9446>`__ Changed the empty state of the Docker tabs to explain how to start monitoring containers when no Docker findings have been received, listing the Docker listener and the docker integration to enable, linking its guide and showing the listener status of the pinned agent.
-  `#9485 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9485>`__ Changed the Deploy new agent wizard to mint enrollment tokens with a 1 day lifetime by default and to offer revoking the earlier active tokens that enrolled no agent.
-  `#9490 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9490>`__ Changed the empty state of the endpoint stats view to name the ``<agent><stats_report>`` option, say that it is off by default and when the first report arrives, link to its reference, and add a Refresh action.
-  `#9494 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9494>`__ Changed the agent group configuration editor to show the line and column of XML format errors, and the group and manager configuration editors to check the XML when typing stops instead of on every keystroke.
-  `#9577 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9577>`__ Polished the Home page: removed the Log data analysis section, replaced the IT Hygiene Operating systems KPI with Platforms, removed the bold style from links that are not titles, narrowed the Incident Response card and colored the neutral KPIs.
-  `#9461 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9461>`__ Changed the Home **Threat intelligence feed** section to say its content comes from the CTI feed and how often it syncs, link to **CTI feed**, and link the **Threat catalog** card to **CTI Explorer**.
-  `#9462 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9462>`__ Changed the AI Assistant empty state, shown while no provider is configured, to say what it answers, what it sends to the provider and what a provider is, with a link to Privacy & data protection; the add provider action now comes first, the example questions are shown as previews and the prompt is centered, with the same layout in Settings.
-  `#9468 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9468>`__ Changed the endpoints list to show the Last keep alive column by default and to show it in relative time with the date in a tooltip, to use an info icon for the not searchable notes, and to show when disconnected agents were last seen in the status info tip.
-  `#9469 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9469>`__ Changed the role mapping rule editor: new rules start empty, the auth context field offers the known fields and warns before saving a field that is not known.
-  `#9650 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9650>`__ Changed the AI Assistant top bar button icon to a sparkle so it is recognized as an AI feature.
-  `#9657 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9657>`__ Changed the empty states of the module Dashboard and Findings tabs to be quicker to scan: a centered, left aligned block that leads with what to try and the actions, then the explanation in short paragraphs, with the checks and steps in lists and the settings and buttons to use in bold.
-  `#9652 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9652>`__ Changed the AI Assistant questions and answers to use the full width of the conversation, aligned with the results card, and raised the contrast of the example questions shown while no provider is configured.
-  `#9671 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9671>`__ Changed the MITRE ATT&CK technique flyout to show the description, sub-techniques, mitigations, groups, software and a findings summary.
-  `#9700 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9700>`__ Changed the AI Assistant to disclose that the user is interacting with an AI: a notice in the welcome state of the full page and the header panel, and a reworded disclaimer under the composer.
-  `#9680 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9680>`__ Changed the agent upgrade errors to stay until dismissed, and the upgrade dialogs to show the target version and that 4.x agents start the upgrade on the manager's next delivery cycle.
-  `#1816 <https://github.com/wazuh/wazuh-dashboard/issues/1816>`__ Aligned the ``dompurify`` version with the platform.
-  `#9803 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9803>`__ Changed the confirmation of the Case tab Clean button to state that the comments are removed too and that the Deleted status keeps the case for history.
-  `#9838 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9838>`__ Changed the texts of the CTI feed app, the registration dialog and the registration banner to name the Open Feed, the Professional Feed and the deployment and to call the Wazuh Console step a registration instead of an activation, and the Syncing badge to the neutral color of the progress bar.
-  `#8523 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8523>`__ `#9170 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9170>`__ Removed the Comms tab from ``Server Management`` > ``Statistics``.

   .. Corrected from the upstream changelog: #9170 removed the Comms tab, so #8523's rename of the Listener Engine tab to Comms is listed here instead of as a change of its own.

-  `#7688 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7688>`__ Removed logic related to manager in favor to cluster management.
-  `#7464 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7464>`__ Removed the monitoring and statistics jobs in the backend side.
-  `#7464 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7464>`__ Removed monitoring and statistics job settings from the configuration.
-  `#7464 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7464>`__ Removed the prompt related to disabled statistics jobs in the **Statistics** application.
-  `#7594 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7594>`__ Removed configuration for modules relying on deprecated daemons: ``wazuh-agentlessd``, ``wazuh-csyslogd``, ``wazuh-dbd``, ``wazuh-integratord``, ``wazuh-maild``, and ``wazuh-reportd``.
-  `#7632 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7632>`__ Removed deprecated modules: OpenSCAP, CIS-CAT, and Osquery.
-  `#7610 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7610>`__ Removed the ``/health-check`` and ``/blank-screen`` frontend routes.
-  `#7610 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7610>`__ Removed the **Miscellaneous** section from **App Settings**.
-  `#7610 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7610>`__ Removed ``customization.logo.healthcheck``, ``checks.api``, ``checks.fields``, ``checks.maxBuckets``, ``checks.metaFields``, ``checks.pattern``, ``checks.setup``, ``checks.template`` and ``checks.timeFilter`` settings.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Removed ``customization.*``, ``alerts.sample.prefix``, ``configuration.ui_api_editable``, ``ip.selector`` settings.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Removed the **App Settings** application.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Removed ``GET /elastic/alerts`` and ``/utils/configuration*`` endpoints.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Removed task to sanitize the custom logos.
-  `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ Removed task to migrate the reports directory.
-  `#7898 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7898>`__ Removed the ``Rules``, ``Decoders``, ``CDB List`` and ``Ruleset test`` apps, whose capabilities are now provided by the Ruleset management plugin.
-  `#7813 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7813>`__ Removed the legacy reporting application, including server routes, UI, PDF generation logic, and related customization settings.
-  `#7888 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7888>`__ Removed several sections from **Server Management** > **Settings** and agent configuration.
-  `#7925 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7925>`__ Removed ``wazuh-alerts*`` index pattern and replaced with ``wazuh-events-v5*`` as the default index pattern. Removed index pattern selector from top navigation bar as index pattern selection is now handled through module-specific configurations.
-  `#7925 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7925>`__ Removed the ``ip.ignore`` and ``pattern`` settings.
-  `#7976 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7976>`__ Removed references to alerts and archives templates.
-  `#7837 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7837>`__ Remove files related to indexer resources from the source code and obtained when installing the dependencies of the ``wazuh`` plugin.
-  `#8048 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8048>`__ Removed deprecated settings of Policy monitoring.
-  `#8053 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8053>`__ Removed the UI permission validation for the upgrade and remove agent actions on Agent management > Summary.
-  `#8100 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8100>`__ Removed ``hideManagerAlerts`` setting.
-  `#8101 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8101>`__ Removed usage of agent ``000``.
-  `#8123 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8123>`__ Removed ``needle`` dependency.
-  `#8123 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8123>`__ Removed ``read-last-lines`` dependency.
-  `#8192 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8192>`__ Removed Key Request configuration options from the Registration Service view.
-  `#7464 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7464>`__ `#7839 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7839>`__ `#985 <https://github.com/wazuh/wazuh-dashboard/issues/985>`__ `#8213 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8213>`__ Removed Sample Data app and related endpoints to manage.

   .. Corrected from the upstream changelog: #8214 (for #8213) hid the Sample Data app before 5.0.0-rc1, so #7464's sample data generators, #7839's alerts sample data adaptation and wazuh/wazuh-dashboard#985's sample data index names are listed here instead of as changes of their own.

-  `#1169 <https://github.com/wazuh/wazuh-dashboard/issues/1169>`__ Removed some options of the manager and agent configuration.
-  `#8305 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8305>`__ Removed the GPG13 option in the Compliance panel in the agent overview.
-  `#8836 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8836>`__ Removed the agents table ``Synced`` column and the agent configuration synchronization badge, deprecated with the ``group_config_status`` and ``mergedSum`` properties of the ``/agents`` endpoint.
-  `#8840 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8840>`__ Removed the usage of the deprecated agent configuration synchronization properties: ``data.configuration`` from ``agents/summary/status``, and ``agent_status.configuration`` and ``last_registered_agent.mergedSum`` from ``/overview/agents``.
-  `#8856 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8856>`__ Removed the upgrade task tracking (in-progress panel, task details modal and ``task_id`` from upgrade responses) from Agent management > Summary, as the Wazuh manager API no longer exposes ``/tasks/status``; replaced by polling the agent's own version (see Added).
-  `#8956 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8956>`__ Removed the usage of the deprecated agent ``node_name`` property (the ``Cluster node`` column of the agents table, the ``Cluster node`` field of the agent details, the ``node_name`` search bar suggestion and CSV column, and the ``node_name`` field requested to the ``/agents`` endpoint) and the deprecated ``GET /agents/{agent_id}/daemons/stats`` endpoint from the API reference and the security actions metadata.
-  `#9115 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9115>`__ Removed the unused dashboard and visualization definition files, and the panel builders they replaced, left over after the dashboards moved to saved objects (see #7815). The dashboards are unaffected: they are built from the ``.ndjson`` definitions.


Security analytics
~~~~~~~~~~~~~~~~~~

-  `#23 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/23>`__ Added KVDBs management feature with detailed views.
-  `#21 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/21>`__ Added Decoders management feature.
-  `#32 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/32>`__ Added Integrations management feature.
-  `#42 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/42>`__ `#480 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/480>`__ `#1694 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1694>`__ Added Log test feature.
-  `#55 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/55>`__ Added space persistence when navigate.
-  `#8164 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8164>`__ Added Filters management feature.
-  `#184 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/184>`__ Added clear space action to the Overview actions button.
-  `#257 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/257>`__ Added modifiers in the dropdown inside the rule creation and edition form.
-  `#307 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/307>`__ Added URL-based rule navigation from Log Test detection results.
-  `#342 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/342>`__ Added ``opensearch_security_analytics.disabledSettings`` configuration to hide specific settings in the UI about Index discarded/unclassified events.
-  `#356 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/356>`__ Added date formatter that respects the dateFormat advanced setting.
-  `#382 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/382>`__ Added a callout to promote pending changes between spaces.
-  `#430 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/430>`__ Unify search, Status/Integration filters and URL-persisted list state across Rules, Decoders, KVDBs, Integrations, Filters and Detectors; add a clickable Integration column CTA to jump to related Decoders/Rules/KVDBs and Detectors.
-  `#459 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/459>`__ Added a documentation link and a brief explanation of each Trace level option to the Log test page.
-  `#473 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/473>`__ Added a Cascade view to an integration's decoders that draws the parent hierarchy as a diagram, with a legend for each decoder state, path tracing on hover and warnings for parent cycles, external parents and truncated hierarchies.
-  `#482 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/482>`__ Added a Visual Editor to the decoder form as an alternative to the YAML editor; anything it cannot represent is kept as it is.
-  `#530 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/530>`__ Added a warning when the root decoder is cleared while the space still has decoders, KVDBs or filters, listing them and offering to clear the normalization resources.
-  `#555 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/555>`__ Added the total results and an enabled/disabled bar under the search bar of every ruleset management table; the bar counts the whole table regardless of the search and filters, and selecting a status filters the table by it.
-  `#9438 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9438>`__ Added a "First step: collect the log" section, with a documentation link, to the "How ruleset management works" panel.
-  `#9441 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9441>`__ Added a help icon next to a disabled integration's status that says what disabled means and how to enable it, and an empty search now names the space it searched and offers to search the standard space.
-  `#10 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/10>`__ Renamed Log types to Integrations.
-  `#10 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/10>`__ Restructured the Ruleset management main menu navigation.
-  `#25 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/25>`__ Hide the Alerts, Correlations and Correlation rules apps from the Ruleset management navigation.
-  `#51 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/51>`__ Changed the management of rules.
-  `#51 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/51>`__ Renamed Detection rules to rules.
-  `#110 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/110>`__ Updated Detectors management feature.
-  `#162 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/162>`__ Rules table and details now display the real integration title.
-  `#354 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/354>`__ Removed the getLogTypeLabel usage across Ruleset management.
-  `#447 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/447>`__ `#540 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/540>`__ `#544 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/544>`__ `#526 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/526>`__ `#543 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/543>`__ Improved the Ruleset management UX: unified the user-facing terminology and documented it in ``TERMINOLOGY.md``, said what each entity and space is for, added a "How ruleset management works" flyout, told the user what to do next on empty lists, replaced the log test status code with a plain-language verdict, gave the remaining dead ends a cause, paired asset identifiers with their name so the root decoder reads as a name instead of ``decoder/core-wazuh-message/0``, labelled each compliance framework's values with its own unit, and made the space policy panel legible: consistent booleans, enrichments as badges, and a hint on every setting saying what it affects, named the Overview space menu Space actions, explained the policy switches in the edit form, named both spaces and when the change applies in the promotion toast, showed the rule level in log test as in the rule form, closed the in-progress toast of detector creation when the result arrives, and filled the detector data source with the data stream of the chosen integration's category, named decoders, KVDBs and filters by name instead of id in their success toasts, and named the target space and the space settings on the promote page, and said in log test that rules only run with an integration selected.
-  `#471 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/471>`__ Renamed the user-facing "Security Analytics" references to "Ruleset management", including the navigation group label, the app title, the root breadcrumb and the "How ruleset management works" flyout.
-  `#518 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/518>`__ Detectors, KVDBs, Decoders and Rules lists now show 50 rows per page by default and offer 10, 25, 50 and 100 rows per page.
-  `#532 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/532>`__ The success toast shown after promoting a space or enabling an integration now says that the changes can take a few minutes to apply and to wait before testing them, and stays on screen longer.
-  `#556 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/556>`__ Gave the Rule, Decoder, KVDB and Filter details flyouts one layout. The asset title is the heading. Enabled and Space, plus Rule level and Rule status for rules or Type for filters, sit next to the view switch. An overview shows the description at full width, hides empty fields and prints date-only values without a time. Detection, Check, MITRE ATT&CK, Compliance, Tags, False positive cases, Content and References are collapsible sections with counts. Long reference URLs are truncated, and IDs and hashes can be copied.
-  `#9461 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9461>`__ Changed the **How ruleset management works** panel and the standard space description to say their content is synced from the CTI feed, which the indexer checks every hour by default, and link to **CTI feed**.
-  `#550 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/550>`__ The disabled Edit, Delete, Create and Rearrange tooltips on Rules, Decoders, KVDBs, Filters and Integrations now explain that test and custom change only through promotion and that content is changed, removed or created in draft and promoted; the row Edit and Delete actions stay in the row actions menu, disabled, in those spaces, also on Filters and Integrations; the Integrations row gets an Edit action in draft that opens the integration in edit mode, and View stays inline in every space; the details page Edit and Delete tooltips say the same; the Custom space tooltips mention promoting through test; the Overview Space actions Edit and Clear space tooltips explain the same.
-  `#1779 <https://github.com/wazuh/wazuh-dashboard/issues/1779>`__ Changed the Node.js version used for development and CI from ``22.22.0`` to ``22.23.4``.
-  `#1816 <https://github.com/wazuh/wazuh-dashboard/issues/1816>`__ Aligned dependency versions with 4.x.
-  `#10 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/10>`__ Removed Threat Intelligence section entirely.
-  `#127 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/127>`__ Removed the Findings app from the Ruleset management plugin.


Notifications
~~~~~~~~~~~~~

-  `#6 <https://github.com/wazuh/wazuh-dashboard-notifications/issues/6>`__ Added Active responses app.
-  `#9436 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9436>`__ Added "Send findings to this channel" to the channel details page and to the channel created message.
-  `#9450 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9450>`__ Added a line to the Channels page that says what a channel is for and links to Create monitor, a tooltip on "Muted", and a link to the Notifications docs in the Help menu.
-  `#3 <https://github.com/wazuh/wazuh-dashboard-notifications/issues/3>`__ Changed category in the side menu to ``Explore``.
-  `#1779 <https://github.com/wazuh/wazuh-dashboard/issues/1779>`__ Changed the Node.js version used for development and CI from ``22.22.0`` to ``22.23.4``.
-  `#1816 <https://github.com/wazuh/wazuh-dashboard/issues/1816>`__ Aligned dependency versions with 4.x.


Alerting
~~~~~~~~

-  `#13 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/13>`__ Added debounce to Document Level Query text inputs.
-  `#31 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/31>`__ Added the "Active Response" monitor type.
-  `#9436 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9436>`__ Added a Create monitor preset, opened from a notification channel, that sends new high and critical findings to that channel.
-  `#3 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/3>`__ Changed category in the side menu to ``Explore``.
-  `#20 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/20>`__ Support ``date`` and ``ip`` type fields in document level queries.
-  `#17 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/17>`__ Hide "Add active response" button for all monitor types except "Per document monitor" / Do not auto-load notification form when adding a trigger.
-  `#83 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/83>`__ Hide the monitors owned by the Ruleset management plugin (``security_analytics``) in the monitors table.
-  `#87 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/87>`__ Hide ``Destinations`` tab.
-  `#86 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/86>`__ Hide ``Document findings`` tab in Active Response and Per document monitor details.
-  `#186 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/186>`__ Allow selecting multiple indices in Active Response and Per document monitors, and watch every findings category in the findings preset.
-  `#9451 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9451>`__ Include the finding title, severity, endpoint, user, source and a link to the finding in the default message of Per document and Active response monitors over findings, and offer these and the other fields of the monitor indices as variables in the message editor.
-  `#1779 <https://github.com/wazuh/wazuh-dashboard/issues/1779>`__ Changed the Node.js version used for development and CI from ``22.22.0`` to ``22.23.4``.
-  `#1816 <https://github.com/wazuh/wazuh-dashboard/issues/1816>`__ Aligned dependency versions with 4.x.


Reporting
~~~~~~~~~

-  `#288 <https://github.com/wazuh/wazuh-dashboard/issues/288>`__ Added notifications plugin in report definition.
-  `#47 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/47>`__ Added missing notification channels in the UI.
-  `#46 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/46>`__ Added HTML template for e-mail notifications.
-  `#51 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/51>`__ Added conditional support for observability dashboards.
-  `#7895 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7895>`__ Export generate pdf report method.
-  `#110 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/110>`__ Added a setting to configure the base URL for the report generated in the notification.
-  `#1779 <https://github.com/wazuh/wazuh-dashboard/issues/1779>`__ Changed the Node.js version used for development and CI from ``22.22.0`` to ``22.23.4``.
-  `#1816 <https://github.com/wazuh/wazuh-dashboard/issues/1816>`__ Aligned dependency versions with 4.x.
-  `#54 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/54>`__ Removed OpenSearch references.


Security
~~~~~~~~

-  `#9433 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9433>`__ Rename the Security app to Users and data access, and explain how dashboard access works on its Get started page.
-  `#1779 <https://github.com/wazuh/wazuh-dashboard/issues/1779>`__ Changed the Node.js version used for development and CI from ``22.22.0`` to ``22.23.4``.
-  `#1816 <https://github.com/wazuh/wazuh-dashboard/issues/1816>`__ Aligned dependency versions with the ``4.x`` line.

Resolved issues
---------------

This release resolves known issues as the following:

Wazuh manager
^^^^^^^^^^^^^

-  `#41327 <https://github.com/wazuh/wazuh/issues/41327>`__ Fixed stale vulnerability findings and an alert per existing vulnerability after vulnerability detection had been disabled on a manager node. Worker nodes now apply the master's ``vulnerability-detection.enabled``, so the module is enabled or disabled for the whole cluster, and a node that ran with it disabled scans every agent once, without alerts, the first time it starts enabled.
-  `#31746 <https://github.com/wazuh/wazuh/issues/31746>`__ Fixed Vulnerability Detector version matcher logic for improved detection accuracy.
-  `#33108 <https://github.com/wazuh/wazuh/issues/33108>`__ Fixed Cloudtrail log ingestion parsing errors.
-  `#34082 <https://github.com/wazuh/wazuh/issues/34082>`__ Fixed ``wazuh-manager-db`` error assigning groups by avoiding the keyentries counter as index.
-  `#35043 <https://github.com/wazuh/wazuh/issues/35043>`__ Fixed token validation race condition after revoke.
-  `#35638 <https://github.com/wazuh/wazuh/issues/35638>`__ Handled the stop signal during vulnerability feed download.
-  `#38511 <https://github.com/wazuh/wazuh/issues/38511>`__ Fixed world-writable permissions on bundled Python files after DEB installation, caused by the permission restoration script following symlinks.
-  `#38589 <https://github.com/wazuh/wazuh/issues/38589>`__ Fixed the agent disconnection sweep running on cluster workers, and fixed manager log files never rotating daily on a manager that was restarted every day.
-  `#38547 <https://github.com/wazuh/wazuh/issues/38547>`__ Fixed the API serving its OpenAPI specification and exact version at ``/openapi.json`` and ``/openapi.yaml`` without authentication.
-  `#38565 <https://github.com/wazuh/wazuh/issues/38565>`__ Bounded the ``search`` query parameter to 1024 characters across every endpoint that accepts it, fixed the API's ``wazuh-db`` socket client raising an unhandled error instead of a clean ``500`` when ``wazuh-db`` closes the connection on an oversized request, and stopped the API from returning ``wazuh-db``'s raw backend error text (including SQL fragments) to the caller.
-  `#38626 <https://github.com/wazuh/wazuh/issues/38626>`__ Fixed ``POST /agents/insert`` accepting an ``id`` outside the signed 32-bit range the manager stores it in, and ``authd``'s auto-assigned id counter wrapping to a negative id once it reached ``INT_MAX``, both of which produced an agent record that could not be queried or deleted. A caller-supplied ``id`` is now rejected when it is out of range or equal to ``0``, and the id counter refuses to wrap, failing the enrollment instead.
-  `#38695 <https://github.com/wazuh/wazuh/issues/38695>`__ Fixed ``wazuh-manager-apid`` and ``wazuh-manager-clusterd`` killing their own freshly started process during an unclean-stop recovery, when the kernel reused a PID recorded in a stale ``.pid`` file for the new instance. ``clean_pid_files()`` now only terminates a process whose creation time predates the stale file, and never the caller's own PID. Also fixed ``delete_child_pids()`` matching a child's pidfile by PID substring, which let a child with PID 16 remove the pidfile of PID 161.
-  `#38638 <https://github.com/wazuh/wazuh/issues/38638>`__ Fixed ``PUT /groups/{group_id}/configuration`` accepting content with no XML elements at all (plain text or a comment-only body), which replaced a group's ``agent.conf`` without any error. Fixed ``PUT /cluster/{node_id}/configuration`` accepting a manager configuration with no ``<cluster>`` or no ``<indexer>`` section at all, which ``GET /cluster/configuration/validation`` also reported as valid but left ``wazuh-manager-clusterd`` (missing ``cluster.key``, which has no default) or ``wazuh-manager-analysisd`` (zero indexer hosts) unable to start on restart. ``cluster`` and ``indexer`` are now mandatory top-level sections of the schema.
-  `#38749 <https://github.com/wazuh/wazuh/issues/38749>`__ Fixed ``install.sh`` silently repointing the host's ``wazuh-manager``/``wazuh-agent`` service to the directory being installed: an install into an alternative ``USER_DIR`` (a sandbox tree, or a package build root) now leaves an existing service definition that names a different directory untouched and warns, unless ``USER_TAKEOVER_SERVICE="y"`` is set. ``USER_REGISTER_SERVICE="n"`` skips the boot integration altogether.
-  `#38810 <https://github.com/wazuh/wazuh/pull/38810>`__ Fixed ``POST /security/user/authenticate/run_as`` returning a token with the service account's static administrator role when the authorization context was empty. An empty context is now resolved against the authorization rules like any other context instead of falling back to those static roles, so it yields a token with no roles under the default ruleset; a user without ``allow_run_as`` posting an empty context now gets the documented 403/6004 instead of a token; the API access log no longer raises on a body that is not an object, which turned the validator's 400 for a ``null``, numeric or boolean body into an unhandled 500 on every endpoint; and the API specification now declares the ``text/plain`` response this endpoint returns with ``raw=true``.
-  `#38855 <https://github.com/wazuh/wazuh/pull/38855>`__ Fixed the API access log writing secrets to ``api.log`` and ``api.json`` in cleartext. Redaction only ever tested the top-level keys of the request body for ``password``, and for ``key`` only on ``/agents`` paths, so a secret one level down -- including in a body the API rejected with a 400, which is logged all the same -- was written out verbatim. The log now masks a set of sensitive field names (``password``, ``key``, ``token``, ``secret``, ``credentials``, ``authorization`` and their ``<prefix>_<name>`` forms) case-insensitively at any depth of the body and in the query string, and no longer writes the ``run_as`` authorization context at ``info`` level, where the ``hash_auth_context`` already on the line identifies it. The context is also hashed as received again, so the hash in the log matches the one stamped into the issued token.
-  `#38874 <https://github.com/wazuh/wazuh/pull/38874>`__ Fixed the API's request-rate limiter being a single global counter shared by every caller: it is now keyed per client address, with a separate, much smaller allowance for unauthenticated/failed-auth requests so they can no longer exhaust an authenticated caller's budget, and rate-limit exhaustion is now logged at WARNING naming the source address. Also fixed a request to a path or method outside the API's specification being billed to the authenticated allowance regardless of whether it carried any credential, since it never reaches the authentication step at all; it is now billed to the smaller, unauthenticated allowance like a genuine authentication failure. Also fixed an authenticated caller already over its per-minute ceiling still paying the full cost of authentication before being rejected; it is now rejected before authentication runs.
-  `#38862 <https://github.com/wazuh/wazuh/issues/38862>`__ Fixed ``/var/wazuh-manager/bin/rbac_control change-password`` failing to change the password of every user it targets. ``update_user`` only lets a reserved user modify another reserved user's password and needs to be told who is asking, which the script never did, so each prompted password was reported as ``FAILED`` with error 5011 (``Administrator users can only be modified by themselves``).
-  `#38633 <https://github.com/wazuh/wazuh/issues/38633>`__ Fixed slow delivery of agent-groups assignments on worker nodes when the assignment reaches the worker before the group itself: the worker now retries the rejected assignment instead of waiting for the checksum mismatch limit. The transient rejection is no longer reported as an error while it is being retried, neither by ``wazuh-manager-db`` on the worker nor by the master node's synchronization log, and exhausting every retry is reported as a warning naming the affected agents.
-  `#38713 <https://github.com/wazuh/wazuh/issues/38713>`__ Fixed the vulnerability scanner deleting every finding of an agent's ``rpm`` and ``deb`` packages when a scan ran without the agent's OS major version or code name. The OS release reaches the scanner only in the OS inventory document a sync session carries alongside its packages, and nothing persisted it between sessions: without it the CNA column family was built from an unsubstituted ``$(MAJOR_VERSION)`` template (``alas_``), every package lookup threw, and the failure was indistinguishable from a clean scan -- so the reconciliation, which pre-loads existing findings as deletions, removed findings it had never evaluated. The Debian families failed the same way silently, through a code name comparison that could not succeed. A package the scanner could not evaluate now keeps its findings and is counted as not evaluated in the scan summary, and a first scan that arrives without a usable OS context no longer clears the agent's existing findings before scanning.
-  `#38938 <https://github.com/wazuh/wazuh/issues/38938>`__ Fixed API validation errors returning the ``jsonschema`` exception text, which embedded the internal schema as a Python dict literal and echoed the submitted value back: a rejected parameter now names itself and the constraint it violated. Bounded ``offset`` at 2147483647, so an out-of-range value is rejected by the specification instead of by ``wazuh-manager-db``, and a request for a cluster node the cluster does not have now answers 404 instead of 200 with the node reported as a failed item.
-  `#39113 <https://github.com/wazuh/wazuh/issues/39113>`__ Fixed ``get_indexer_client()`` raising ``AttributeError: 'str' object has no attribute 'get'`` when reading ``indexer.ssl.certificate_authorities``, ``certificate``, and ``key`` from the manager configuration, which kept the indexer task manager from ever starting ``disconnected_agent_sync``, ``active_response_task``, and ``metrics_snapshot`` on a manager with a correctly configured indexer. The reader still expected the shape the old pseudo-XML parser produced; it now matches the shape the schema-validated configuration loader returns. Also fixed the same function requiring ``certificate``, ``key``, and ``certificate_authorities`` to be present, when the configuration schema documents all three as optional (client certificate and CA pinning are opt-in; the indexer connection otherwise falls back to basic auth over the system trust store) and the manager's own C++ indexer connector already treats them that way. Also fixed the SSL context only trusting the first entry of ``certificate_authorities``, silently ignoring the rest; the C++ indexer connector already merges every configured CA into the trust store, which the Python client now does too, so a CA rotation with both the old and new CA listed no longer breaks the connection as soon as the indexer presents a certificate signed by the second one. Also fixed a bad certificate/key/CA path escaping as a raw ``FileNotFoundError`` instead of an ``IndexerUnavailableError`` naming the SSL context as the failure point. Also fixed a blank entry in ``certificate_authorities`` being silently dropped instead of rejected, which could mask a misconfigured CA behind an apparently working connection using the remaining entries.
-  `#39114 <https://github.com/wazuh/wazuh/issues/39114>`__ Fixed ``wazuh-manager-control`` failing to reclaim ``start-script-lock`` when it was left behind without its pid file, which happens when the owning process dies between creating the lock directory and recording its pid in it. ``start`` and ``status`` failed indefinitely with ``Another instance is locking this process`` until the directory was removed by hand; a lock left with no pid file is now treated as stale and reclaimed, the same as one whose recorded pid no longer exists. Also fixed ``wazuh-manager-control status`` reporting ``wazuh-manager-authd`` as not running, and exiting non-zero, on a manager with ``auth.disabled`` set to ``true``, where ``start`` deliberately does not launch it; container healthchecks built on ``status`` restart-looped such a manager.
-  `#38906 <https://github.com/wazuh/wazuh/issues/38906>`__ Fixed the indexer health monitor taking a node out of rotation when its ``GET /_cat/health`` probe got an HTTP 429 (for example a tripped parent circuit breaker). Every consumer of the indexer connector then stopped sending for at least one probe interval: the engine's event queue filled and could discard events, and inventory-sync answered agents 503 and failed bulk flushes with ``No available server``, although the node was alive and only asking for less load. A 429 now marks the node as throttled: it stays in rotation and each request backs off on its own 429s; only a transport failure, 401/403, any other 4xx, a 5xx or a red cluster mark it unavailable. With several nodes, the selector prefers an available node over a throttled one. The log names the cause (``HTTP 429 circuit_breaking_exception: …``) instead of ``Client error``, warns when the breaker reports ``PERMANENT`` durability, and logs both transitions once. The first retry of the connector's backoff now waits a random time between the base delay and 1.5 times it, so connectors rejected in the same instant no longer retry in lockstep. The vulnerability scanner still refuses an agent's rescan request with ``503 indexer_unavailable`` while every host is throttled, so the agent keeps the request pending instead of having it dead-lettered by a long throttle.
-  `#41086 <https://github.com/wazuh/wazuh/issues/41086>`__ Fixed the closing message of a manager ``install.sh``: on a systemd host it now prints ``systemctl daemon-reload && systemctl enable --now wazuh-manager`` to start the manager, and the ``wazuh-manager-authd --create-enrollment-token`` command to enroll agents instead of "add each agent to the manager".
-  `#41105 <https://github.com/wazuh/wazuh/issues/41105>`__ Fixed ``PUT /cluster/restart`` and ``PUT /cluster/reload`` reporting the master node both as affected and as failed with error 1730 ("Node does not exist") when ``nodes_list`` named it together with another node: the master is now left out of the request sent to the workers and restarted or reloaded only locally. An empty node name in ``nodes_list`` is now refused with 400.
-  `#41106 <https://github.com/wazuh/wazuh/issues/41106>`__ Fixed three gaps in the Server API security endpoints. Linking a role a user already has, or a policy a role already has, with ``position`` reported success and changed nothing; it now fails with ``4017``/``4011`` as it does without ``position``. ``POST``/``PUT /security/policies`` now refuse (``4006``) an effect other than ``allow`` or ``deny`` -- anything else was evaluated as a deny -- and actions or resource types missing from the RBAC catalog, and refuse empty ``actions`` or ``resources`` (``400``); ``POST``/``PUT /security/rules`` refuse (``4003``) rules with keys other than ``AND``, ``OR``, ``NOT``, ``MATCH``, ``MATCH$``, ``FIND`` and ``FIND$``, and empty rules, operators or functions (``{"MATCH": {}}`` matched every authorization context). ``auth_token_exp_timeout`` is now bounded to the int32 maximum the spec declares (``2147483647``) through ``PUT /security/config`` and in ``security.yaml``: a larger value issued tokens that never expired.
-  `#41047 <https://github.com/wazuh/wazuh/issues/41047>`__ Fixed ``systemctl restart wazuh-manager`` doing nothing when it arrives during a reload, and the API reporting every daemon as restarting after a killed restart or reload.

Wazuh agent
^^^^^^^^^^^

-  `#41678 <https://github.com/wazuh/wazuh/issues/41678>`__ Fixed the CIS audit configuration file mode checks in the AlmaLinux 9 and 10, Rocky Linux 9 and 10, and Ubuntu 22.04 policies failing compliant hosts and passing hosts with 644 files: their rule chained a second ``->`` that the SCA parser reads as part of one pattern.
-  `#41803 <https://github.com/wazuh/wazuh/issues/41803>`__ Fixed the process inventory splitting ``process.args`` on commas and joining arguments that contain spaces, reporting only the executable as ``process.command_line`` on Linux, counting characters instead of arguments in Windows ``process.args_count``, and reporting a ``modified`` event on every scan for Windows processes whose command line holds NUL characters, such as ``WmiPrvSE.exe``.
-  `#39182 <https://github.com/wazuh/wazuh/issues/39182>`__ Reported launchd ``ProgramArguments``, ``WatchPaths`` and ``QueueDirectories`` on macOS as one array element per plist entry instead of a single space-joined string.
-  `#40673 <https://github.com/wazuh/wazuh/issues/40673>`__ Fixed SCA checks that failed compliant hosts or passed non-compliant ones: the mail transfer agent local-only check inverted in 10 RHEL-family policies, the bootloader ``audit=1`` and ``audit_backlog_limit`` checks reading ``/etc/default/grub`` in the Debian 12, Debian 13 and Ubuntu 22.04 policies, and the sudo authentication timeout check failing compliant values in the Debian 12 and 13 policies.
-  `#41385 <https://github.com/wazuh/wazuh/issues/41385>`__ Fixed the CIS Oracle Linux 10 SCA check 38531 (bootloader password is set) failing on every host, including those with a GRUB2 password, because of a stray quote at the end of its rule.
-  `#41520 <https://github.com/wazuh/wazuh/pull/41520>`__ Hardened the WPK package extraction of the agent upgrade module.
-  `#41295 <https://github.com/wazuh/wazuh/pull/41295>`__ Hardened the FIM database search for the entries stored under a removed path.
-  `#40349 <https://github.com/wazuh/wazuh/pull/40349>`__ Fixed ``wazuh-modulesd`` waiting indefinitely on a command that ignored its timeout; the command's process group is now stopped after ``wazuh_modules.kill_timeout``.
-  `#40349 <https://github.com/wazuh/wazuh/pull/40349>`__ Fixed the Office 365 and GitHub modules skipping the rest of a collection window after a response larger than ``curl_max_size``; only that response is now skipped, with a warning.
-  `#40349 <https://github.com/wazuh/wazuh/pull/40349>`__ Fixed the AWS and GCP modules stopping when a command could not be run.
-  `#40349 <https://github.com/wazuh/wazuh/pull/40349>`__ Fixed the agent upgrade reporting an installer that timed out as dispatched.
-  `#40114 <https://github.com/wazuh/wazuh/issues/40114>`__ Fixed RPM agent removal leaving the agent key and re-enrollment secret behind.
-  `#41082 <https://github.com/wazuh/wazuh/issues/41082>`__ Fixed RPM agent removal reporting a ``client.keys.rpmsave`` copy that it then deletes.
-  `#39991 <https://github.com/wazuh/wazuh/issues/39991>`__ Fixed agent daemons using up to 2x memory on aarch64 with glibc 2.43.
-  `#29668 <https://github.com/wazuh/wazuh/issues/29668>`__ Fixed FIM checksum calculation that was incorrectly ignoring some file fields.
-  `#30513 <https://github.com/wazuh/wazuh/issues/30513>`__ Fixed syscollector reporting duplicate and bogus packages on macOS arm64.
-  `#32915 <https://github.com/wazuh/wazuh/issues/32915>`__ Fixed ``agent_control`` not displaying agent status information.
-  `#35071 <https://github.com/wazuh/wazuh/issues/35071>`__ Fixed SCA handling of invalid operators and missing values in regex patterns.
-  `#35162 <https://github.com/wazuh/wazuh/issues/35162>`__ Fixed FIM inventory reporting file modification time as 1970-01-01.
-  `#41236 <https://github.com/wazuh/wazuh/pull/41236>`__ Hardened agent Auditd plugin socket creation.
-  `#35169 <https://github.com/wazuh/wazuh/issues/35169>`__ Fixed agent automatic reload failing after receiving centralized configuration.
-  `#35248 <https://github.com/wazuh/wazuh/issues/35248>`__ Fixed syscollector false positive package detection on macOS.
-  `#35329 <https://github.com/wazuh/wazuh/issues/35329>`__ Fixed agent uninstall on Windows after a WPK upgrade.
-  `#40949 <https://github.com/wazuh/wazuh/issues/40949>`__ Fixed the Windows agent installer failing on hosts without VBScript.
-  `#35955 <https://github.com/wazuh/wazuh/issues/35955>`__ Fixed wodle command argument construction for Windows paths.
-  `#41132 <https://github.com/wazuh/wazuh/pull/41132>`__ Fixed ``block-ip`` reporting failed firewall commands as successful instead of trying the next method.
-  `#35960 <https://github.com/wazuh/wazuh/issues/35960>`__ Prevented Windows agent restart abort when the service is already stopping.
-  `#35978 <https://github.com/wazuh/wazuh/issues/35978>`__ Fixed timeout message displayed after a 4.13-to-5.0 upgrade on Windows.
-  `#35979 <https://github.com/wazuh/wazuh/issues/35979>`__ Fixed agent disconnection on direct 4.13-to-5.0 custom WPK upgrade.
-  `#35988 <https://github.com/wazuh/wazuh/issues/35988>`__ Excluded ``/bin`` and ``/sbin`` from FIM monitored directories on usrmerge distributions.
-  `#36002 <https://github.com/wazuh/wazuh/issues/36002>`__ Expanded Windows environment variables in SCA rule inputs.
-  `#36092 <https://github.com/wazuh/wazuh/issues/36092>`__ Honored the shutdown signal in ``agent-upgrade`` ``StartMQ`` to avoid timeout warning on agent stop.
-  `#36126 <https://github.com/wazuh/wazuh/issues/36126>`__ Adjusted DockerListener messages as log entries to fix event categorization.
-  `#36134 <https://github.com/wazuh/wazuh/issues/36134>`__ Dropped orphan paths before promoting on agent startup to fix FIM.
-  `#38825 <https://github.com/wazuh/wazuh/issues/38825>`__ Fixed the agent stopping every timer-driven message for the duration of a backward system-clock jump.
-  `#37653 <https://github.com/wazuh/wazuh/issues/37653>`__ Lowered the ``wazuh-agentd`` connection socket error log to debug level to avoid duplicating the "Lost connection with manager" error on transient disconnections.
-  `#37626 <https://github.com/wazuh/wazuh/issues/37626>`__ Fixed a race condition when saving the Logcollector file status on shutdown.
-  `#37656 <https://github.com/wazuh/wazuh/issues/37656>`__ Fixed an unbounded memory leak in ``wazuh-modulesd`` caused by a missing RPM macro context cleanup on every package scan cycle.
-  `#37993 <https://github.com/wazuh/wazuh/issues/37993>`__ Fixed ``wazuh-syscheckd`` failing the ``file_entry.checksum`` NOT NULL constraint when the deferred sync-flag update ran for an entry deleted during the scan.
-  `#37993 <https://github.com/wazuh/wazuh/issues/37993>`__ Fixed ``wazuh-syscheckd`` failure on shutdown, which logged "Invalid handle value", crashed the process, and left a stale PID file.
-  `#38065 <https://github.com/wazuh/wazuh/issues/38065>`__ Fixed SCA and Syscollector sync threads not blocking ``SIGTERM``, which could cause the shutdown handler to run on a module thread instead of the main thread and time out joining it.
-  `#38212 <https://github.com/wazuh/wazuh/issues/38212>`__ Fixed the Windows agent leaving the FIM synchronization database open when the service stopped, which left the ``queue\`` directory behind after an uninstall without purge.
-  `#38646 <https://github.com/wazuh/wazuh/pull/38646>`__ Fixed SCA HIPAA compliance mappings across policy checks.
-  `#38736 <https://github.com/wazuh/wazuh/pull/38736>`__ Fixed two CIS Amazon Linux 2023 SCA checks (``gpgcheck``, ``vsftpd``) reporting false-positives on compliant systems.
-  `#38829 <https://github.com/wazuh/wazuh/issues/38829>`__ Fixed Coverity findings across agent components (``syscheckd``, ``sca``, ``agent-info``, ``https_client``, ``agent-upgrade``, and ``shared``).
-  `#38850 <https://github.com/wazuh/wazuh/issues/38850>`__ Fixed missing ``<manager>`` block on Debian 10 unattended DEB installs.
-  `#39162 <https://github.com/wazuh/wazuh/issues/39162>`__ Fixed the macOS agent package installing the Linux SCA policy on newer macOS releases.
-  `#38975 <https://github.com/wazuh/wazuh/pull/38975>`__ Fixed SCA PCI-DSS compliance mappings, updated from v3.2.1 to v4.0 numbering.
-  `#38928 <https://github.com/wazuh/wazuh/issues/38928>`__ Fixed the CIS Amazon Linux 2023 SCA policy: check 31170 was named for the GID 0 default group control it does not test (its rule actually tests the root password), and check 31172 was a byte-identical duplicate of 31171, both testing ``/etc/passwd`` permissions and inflating compliance scores.
-  `#38914 <https://github.com/wazuh/wazuh/issues/38914>`__ Fixed the default agent nodiff list not protecting ``/etc/shadow`` and real key paths.
-  `#39309 <https://github.com/wazuh/wazuh/issues/39309>`__ Fixed SCA HIPAA compliance values using parenthesized notation, which the dashboard's Regulatory Compliance catalogue doesn't recognize; converted to the dotted notation the catalogue expects.
-  `#39514 <https://github.com/wazuh/wazuh/pull/39514>`__ Fixed SCA ISO 27001 compliance mappings, remapped from the superseded 2013 numbering to 2022 Annex A.
-  `#39192 <https://github.com/wazuh/wazuh/issues/39192>`__ Fixed the ``block-ip`` active response not blocking IPs on a default macOS install.
-  `#41683 <https://github.com/wazuh/wazuh/issues/41683>`__ Fixed the Windows ``block-ip`` active response reporting an IP as blocked when Windows Firewall doesn't enforce the block on the networks in use.
-  `#39667 <https://github.com/wazuh/wazuh/issues/39667>`__ Fixed ``azure-logs`` logging a collection whose Python script failed as finished: a non-zero exit code is now reported as a warning, the script output that is not in its log format (e.g. a Python traceback) is logged as an error, also after a timeout, and the request, container and domain are logged as failed instead of finished. A script that cannot be executed, e.g. because ``python3`` is missing, is now reported and no longer stops the module.
-  `#39869 <https://github.com/wazuh/wazuh/pull/39869>`__ Fixed FIM scan hanging when a monitored file is replaced by a FIFO.
-  `#39998 <https://github.com/wazuh/wazuh/pull/39998>`__ Fixed the Debian 13 SCA policy reusing the Debian 12 check IDs, renumbering it to a dedicated 42000+ range.
-  `#40307 <https://github.com/wazuh/wazuh/pull/40307>`__ Fixed MITRE ATT&CK mappings across 64 SCA policies: removed Windows-only and cloud-only techniques from Linux and macOS checks, removed the reconnaissance technique ``T1595`` from all of them, updated revoked technique IDs to their current successors, and added missing parent techniques.
-  `#40413 <https://github.com/wazuh/wazuh/pull/40413>`__ Fixed a stray trailing period in the ``/etc/crontab`` permissions remediation, duplicated across 25 SCA policies, and restored a missing command in the gfs2 kernel module remediation example in the CIS Ubuntu 24.04 and 26.04 policies.
-  `#40706 <https://github.com/wazuh/wazuh/issues/40706>`__ Fixed Logcollector losing lines after an in-place file truncation.
-  `#40433 <https://github.com/wazuh/wazuh/pull/40433>`__ Fixed generic MITRE ATT&CK technique bundles reused across 3,158 unrelated SCA checks in 69 policies, replacing them with mappings based on what each check controls.
-  `#41094 <https://github.com/wazuh/wazuh/issues/41094>`__ Fixed the agent RPM not declaring ``procps`` and ``findutils``.
-  `#40571 <https://github.com/wazuh/wazuh/pull/40571>`__ Fixed SCA ``remediation`` text stored as flattened single-line prose, which collapsed lists, warnings, and multi-step commands into one run-on sentence; converted all 11,258 remediation fields across all 72 SCA policies to structured Markdown (lists, bold, fenced code blocks), matching the dashboard's new Markdown renderer for the SCA Check Details view.
-  `#40709 <https://github.com/wazuh/wazuh/issues/40709>`__ Fixed Windows per-user packages, such as Microsoft Store apps and OneDrive, being reported as uninstalled while their user is not logged on.
-  `#41075 <https://github.com/wazuh/wazuh/issues/41075>`__ Fixed ``wazuh-control restart`` leaving the agent stopped when ``wazuh-agent.service`` runs it: while the unit is running, ``wazuh-control stop``, ``restart`` and ``reload`` now hand the action to ``systemctl``.
-  `#41244 <https://github.com/wazuh/wazuh/pull/41244>`__ Fixed the "Ensure accounts in /etc/passwd use shadowed passwords" SCA check, which always failed in the Amazon Linux 2023, Debian 11 to 13 and Ubuntu 18.04 policies and always passed in the other 18 Linux policies that have it. It now fails only when an ``/etc/passwd`` entry has a password field other than ``x``.
-  `#40944 <https://github.com/wazuh/wazuh/issues/40944>`__ Fixed the Windows agent crashing shortly after starting on Windows Server 2012 R2.
-  `#40711 <https://github.com/wazuh/wazuh/issues/40711>`__ Fixed Windows users inventory reporting the account comment as ``user.full_name`` and ``0`` as ``user.password.last_change``. The account comment is no longer reported.
-  `#40946 <https://github.com/wazuh/wazuh/issues/40946>`__ Fixed Logcollector losing lines when a truncated file grew past the old read position before the next check.
-  `#41047 <https://github.com/wazuh/wazuh/issues/41047>`__ Fixed ``systemctl restart wazuh-agent`` during a reload restarting only ``wazuh-agentd``, and the ms-graph, office365, github, aws, azure and command modules losing every event after ``wazuh-agentd`` restarts.
-  `#41165 <https://github.com/wazuh/wazuh/issues/41165>`__ Fixed the "Ensure sudo is installed." check passing when sudo is not installed and failing on aarch64 in the AlmaLinux 8, 9 and 10, Amazon Linux 2023, CentOS 8, 9 and 10, and Oracle Linux 9 and 10 SCA policies. The check now queries the local rpm database instead of ``dnf``.
-  `#41622 <https://github.com/wazuh/wazuh/issues/41622>`__ Fixed who-data falling back to real-time on EL hosts without ``service``.
-  `#41621 <https://github.com/wazuh/wazuh/issues/41621>`__ Fixed the FIM who-data Audit plugin configuration file having a looser owner and mode than the CIS benchmarks require. The agent now sets it to root:root and 0640 or stricter on every start.
-  `#41692 <https://github.com/wazuh/wazuh/issues/41692>`__ Fixed the enrollment-token bootstrap giving up on ``/enroll`` refusals the manager can later accept: a missing group, a duplicate agent, enrollment disabled and a manager that cannot judge the credential are retried with the same token, and a missing or wrong ``authd.pass`` or an unrecognised ``401`` for about a minute. A credential-less token now enrolls through the verified token path with the configured ``authd.pass``, whatever ``<verification_mode>`` and ``<enrollment><enabled>`` say, and every exit names the manager's reason.
-  `#41692 <https://github.com/wazuh/wazuh/issues/41692>`__ Fixed SCA ``f:`` and ``d:`` rules not accepting a list of paths: as in 4.x, the target is split on commas, so a path that contains a comma cannot be checked. A policy file or check whose id is already in use is now skipped with a warning instead of being loaded twice.
-  `#41692 <https://github.com/wazuh/wazuh/issues/41692>`__ Fixed the Docker listener reporting "Docker service is not running" forever when the Docker SDK is missing or broken; it now exits naming the missing module or the import error.
-  `#41692 <https://github.com/wazuh/wazuh/issues/41692>`__ Fixed the agent uninstall check misreading a configuration with more than one ``<package_uninstallation>`` value; the last one is used, as the agent does.
-  `#41671 <https://github.com/wazuh/wazuh/issues/41671>`__ Fixed the Linux services inventory listing only the systemd units loaded in memory. Installed unit files that systemd has not loaded are now reported as stopped services, so loading or unloading a unit no longer reports it as installed or deleted, and starting or stopping it is reported as started or stopped.
-  `#41684 <https://github.com/wazuh/wazuh/issues/41684>`__ Fixed the macOS users inventory reporting every account as modified when a user is created. ``user.groups`` and ``group.users`` no longer list local groups reached only through nesting.
-  `#42312 <https://github.com/wazuh/wazuh/pull/42312>`__ Fixed the "Ensure Security Auditing Retention Is Enabled" check of the macOS 13, 14, 15 and 26 SCA policies reporting compliant hosts as Failed or Not applicable. The rules now read the ``expire-after`` value of ``/etc/security/audit_control`` in the ``audit_control(5)`` format: one or two values joined by ``AND`` or ``OR``, with case-sensitive suffixes.

.. Dropped from the upstream changelog: https://github.com/wazuh/wazuh/issues/36061 made sync_end_delay interruptible, but #38394 removed the wait and #39858 the option before 5.0.0-rc1, and 4.x never had either.

Wazuh indexer
^^^^^^^^^^^^^

-  `#1532 <https://github.com/wazuh/wazuh-indexer/issues/1532>`__ Fix the ownership and permissions of ``/etc/default/wazuh-indexer`` in DEB packages.
-  `#1951 <https://github.com/wazuh/wazuh-indexer/issues/1951>`__ Fix the ``wazuh-indexer`` user and group left behind when the package is purged, and hand the files it keeps over to root.
-  `#2210 <https://github.com/wazuh/wazuh-indexer/pull/2210>`__ Fix the order of the RPM package changelog so the 5.0.0 entry comes before 4.14.12.


Plugins
~~~~~~~

-  `#40207 <https://github.com/wazuh/wazuh/issues/40207>`__ Fix ``host.os.kernel`` being an object in the system inventory, against WCS, and replace ``host.os.distribution.release`` with ``host.os.display_version``.


Security analytics
~~~~~~~~~~~~~~~~~~

-  `#127 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/127>`__ `#285 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/285>`__ `#1529 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1529>`__ Fix Sigma rules never matching values that contain spaces.
-  `#1518 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1518>`__ `#1527 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1527>`__ Fix rules with a negated filter never firing on events that lack the filtered field.
-  `#335 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/335>`__ Fix Sigma ``|re`` anchors and ``|gt``/``|gte``/``|lt``/``|lte`` modifiers never matching.
-  `#182 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/182>`__ Fix Sigma conditions not recognizing uppercase ``AND``, ``OR`` and ``NOT``.
-  `#82 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/82>`__ `#148 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/148>`__ Fix findings skipping correlation while the correlation indices are being created.
-  `#1730 <https://github.com/wazuh/wazuh-indexer/issues/1730>`__ Fix errors logged by correlation and detector deletion right after startup.
-  `#282 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/282>`__ Fix duplicated log type initialization errors at node startup.
-  `#1583 <https://github.com/wazuh/wazuh-indexer/issues/1583>`__ Fix ANTLR version mismatch warnings logged at startup.
-  `#313 <https://github.com/wazuh/wazuh-indexer-security-analytics/issues/313>`__ Fix Sigma rule conversion errors and invalid CIDR prefixes not being reported.


Alerting
~~~~~~~~

-  `#176 <https://github.com/wazuh/wazuh-indexer-alerting/issues/176>`__ Fix doc-level monitors reporting at most 10 matching queries per run.
-  `#1876 <https://github.com/wazuh/wazuh-indexer/issues/1876>`__ Fix doc-level monitors skipping documents when search backpressure cancels their percolate search.
-  `#1518 <https://github.com/wazuh/wazuh-indexer-plugins/issues/1518>`__ Fix rules over a field the source index does not map being silently dropped.
-  `#1746 <https://github.com/wazuh/wazuh-indexer/issues/1746>`__ Fix a memory leak in doc-level monitors that exhausted the Java heap.
-  `#1730 <https://github.com/wazuh/wazuh-indexer/issues/1730>`__ `#1731 <https://github.com/wazuh/wazuh-indexer/issues/1731>`__ Fix errors from unresolved query index aliases and lock acquisition races during monitor runs.
-  `#1770 <https://github.com/wazuh/wazuh-indexer/issues/1770>`__ `#1867 <https://github.com/wazuh/wazuh-indexer/issues/1867>`__ `#2003 <https://github.com/wazuh/wazuh-indexer/issues/2003>`__ `#2175 <https://github.com/wazuh/wazuh-indexer/issues/2175>`__ Fix node restarts being logged as errors and workflow alert failures being logged twice.
-  `#1577 <https://github.com/wazuh/wazuh-indexer/issues/1577>`__ Fix SLF4J "no provider" warnings at startup.
-  `#1968 <https://github.com/wazuh/wazuh-indexer/issues/1968>`__ Fix doc-level monitor runs being abandoned, or losing documents, when their detector is updated while they run.
-  `#2108 <https://github.com/wazuh/wazuh-indexer/issues/2108>`__ Fix monitor and workflow updates failing with a version conflict when a run updates the monitor metadata at the same time.


Common utils
~~~~~~~~~~~~

-  `#1867 <https://github.com/wazuh/wazuh-indexer/issues/1867>`__ Fix ``AlertingException.wrap()`` logging the same failure once per call-stack layer and resetting its status to 500.


Wazuh dashboard
^^^^^^^^^^^^^^^

-  `#1277 <https://github.com/wazuh/wazuh-dashboard/issues/1277>`__ Fixed health check padding styles.
-  `#1399 <https://github.com/wazuh/wazuh-dashboard/issues/1399>`__ Prevented an infinite remount loop when navigating from an app before its bundle finishes loading.
-  `#1569 <https://github.com/wazuh/wazuh-dashboard/issues/1569>`__ Fixed the error toast full error modal to show the root cause of the failure instead of an unrelated backend exception.
-  `#1568 <https://github.com/wazuh/wazuh-dashboard/issues/1568>`__ Fixed the empty error message in the dashboard save failure toast.
-  `#1619 <https://github.com/wazuh/wazuh-dashboard/issues/1619>`__ Fixed the dashboard keystore being created readable by every user.
-  `#9257 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9257>`__ Fixed the RPM package removal leaving the kept configuration files owned by the removed ``wazuh-dashboard`` user.
-  `#1638 <https://github.com/wazuh/wazuh-dashboard/issues/1638>`__ Fixed the not ready page claiming success before the health checks ran, and the indexer error log losing the cause.
-  `#9283 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9283>`__ Fixed the browser tab title to read ``<app> - Wazuh``, and its fallback to read Wazuh instead of OpenSearch Dashboards.
-  `#1653 <https://github.com/wazuh/wazuh-dashboard/issues/1653>`__ Fixed the RPM package removal leaving the ``wazuh-dashboard`` service enabled with a dangling systemd link.
-  `#1697 <https://github.com/wazuh/wazuh-dashboard/issues/1697>`__ Fixed the dashboard certificate leaving out the addresses of interfaces that do not hold the default route.
-  `#1698 <https://github.com/wazuh/wazuh-dashboard/issues/1698>`__ Fixed the About page heading and description, and replaced the app version with the app build.
-  `#1714 <https://github.com/wazuh/wazuh-dashboard/issues/1714>`__ Fixed the dashboard not stopping on a stop request received during startup, leaving the service failed.
-  `#1736 <https://github.com/wazuh/wazuh-dashboard/issues/1736>`__ Fixed the export button of table visualizations on dashboards being covered by the panel header when the panel title is hidden.
-  `#1726 <https://github.com/wazuh/wazuh-dashboard/issues/1726>`__ Fixed the credential resolver keeping the old indexer and Server API passwords after those components are reinstalled.
-  `#1777 <https://github.com/wazuh/wazuh-dashboard/issues/1777>`__ Fixed the "Enable AI features" advanced setting being read-only for every user, and it is now shown only when the indexer has the ML Commons plugin.
-  `#9753 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9753>`__ Fixed the ``uiSettings.overrides`` of settings whose key has dots, such as ``enrollment.dns``, which broke Advanced settings.

Plugins
~~~~~~~

-  `#9472 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9472>`__ Fixed long values and the header links running past the right edge of the Document Details flyout.
-  `#9471 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9471>`__ Fixed the requirement panel of the regulatory compliance modules hiding the rule title when an agent is pinned, and list values running together in the findings tables of flyouts.
-  `#9596 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9596>`__ Fixed the Dev Tools autocomplete suggestions, which were not inserted into the editor when clicked.
-  `#9605 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9605>`__ Fixed Deploy new agent sending users to the docs for other packages and asking for a Bash shell: step 1 now links the supported systems, and one line above the install command says how to run it.
-  `#9604 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9604>`__ Fixed Deploy new agent accepting a stored enrollment token without a warning: a pasted token is now checked against the token list and flagged when it is unknown, revoked, expired, exhausted or names another manager address.
-  `#9603 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9603>`__ Fixed the Windows install command of Deploy new agent, which returned before the installer finished, so the start command failed with "The service name is invalid".
-  `#1725 <https://github.com/wazuh/wazuh-dashboard/issues/1725>`__ Fixed the Linux install commands of Deploy new agent, which installed the agent without checking its package signature.
-  `#9583 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9583>`__ Fixed the remove agent dialogs, which claimed that a running agent registers again by itself.
-  `#1520 <https://github.com/wazuh/wazuh-dashboard/issues/1520>`__ Added the missing ``Secure`` flag to the ``wz-api`` cookie, and added the ``X-Content-Type-Options`` and ``Strict-Transport-Security`` response headers.
-  `#7922 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/7922>`__ Fixed a hardcoded version value in the **Deploy agent** wizard.
-  `#1052 <https://github.com/wazuh/wazuh-dashboard/issues/1052>`__ Fixed styling issues for v9 theme.
-  `#8094 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8094>`__ Fixed a visual bug in SCA score decimal precision on the Agent Overview.
-  `#8149 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8149>`__ Fixed the agent stats view was innaccesible for some version combinations.
-  `#8191 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8191>`__ Fixed the button tooltip showing administrator role requirement where it wasn't needed.
-  `#1164 <https://github.com/wazuh/wazuh-dashboard/issues/1164>`__ Fixed a message in the group selector of the deploy new agent guide related to missing permissions when there was no groups available or they could not be obtained.
-  `#8033 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8033>`__ Fixed the under evaluation filter was removed on filter addition in Vulnerability Detection.
-  `#8266 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8266>`__ Fixed home KPIs not being vertically centered.
-  `#8309 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8309>`__ Fixed MITRE ATT&CK Findings data grid not spanning the full available width.
-  `#8470 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8470>`__ Fixed MITRE ATT&CK overview and pinned-agent dashboard visualization titles and layout.
-  `#8387 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8387>`__ Fixed pinned agent being lost when opening module links (FIM, SCA, Vulnerability Detection, MITRE ATT&CK, agent menu) in a new tab from the agent overview.
-  `#8471 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8471>`__ Fixed File Integrity Monitoring files inventory table layout by using smaller default widths for ``file.owner``, ``file.uid``, and ``file.size``, allowing ``file.path`` to use more horizontal space.
-  `#8325 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8325>`__ Fixed long labels in IT Hygiene horizontal bar visualizations causing display issues.
-  `#8515 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8515>`__ Fixed rendering of the Tactics and Techniques cells in the MITRE ATT&CK flyout.
-  `#133 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/133>`__ Fixed custom filter buttons not being rendered in PDF reports.
-  `#8575 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8575>`__ Fixed MITRE technique fields being truncated in the Document Details flyout by showing the full list of clickable items.
-  `#8607 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8607>`__ Fixed FIM visualizations height.
-  `#8652 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8652>`__ Fixed the GitHub link in the About page pointing to the legacy ``wazuh-kibana-app`` repository.
-  `#8694 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8694>`__ Fixed SCA module columns width.
-  `#8705 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8705>`__ Fixed the Home KPI's visualization persistent filters.
-  `#8766 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8766>`__ Fixed Server Management Settings crashing or showing a blank page for users without permission to read the manager configuration.
-  `#8775 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/8775>`__ Fixed the MITRE ATT&CK Framework tab not applying the date range and fetch filters.
-  `#9015 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9015>`__ Fixed the Controls tab showing 0 results by adding missing regulatory compliance requirement definitions for PCI DSS, GDPR, HIPAA, NIST 800-53, FedRAMP, ISO 27001, CMMC, TSC, and NIS2, and added an "Others" breakdown showing findings tagged with unrecognized requirement values.
-  `#9023 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9023>`__ Fixed sorting not working in the Server management > Security tables (Roles, Policies, Users, and Roles mapping), and removed the sort affordance from columns the server API cannot sort.
-  `#9037 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9037>`__ Fixed the Findings data grid crashing and losing every column when a configured column's field does not exist in the index pattern.
-  `#9048 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9048>`__ Fixed the Server API proxy reporting rejected requests as server errors: ``POST /api/request`` now answers with the status the Server API returned instead of turning every 400 or 404 into a 500.
-  `#9114 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9114>`__ Fixed Settings, Management, and the Dev Tools app rendering a blank page when navigated to with a missing or unrecognized ``tab`` query parameter.
-  `#9116 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9116>`__ Fixed the API console's request and RBAC action catalogues drifting from the Server API.
-  `#9108 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9108>`__ Fixed the PCI DSS compliance requirement descriptions being a stale mix of v3.2.1 and v4.0 wording by rewriting the whole dictionary against PCI DSS v4.0, adding the requirement codes the detection rules report, and dropping the ones v4.0 retired.
-  `#9112 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9112>`__ Fixed the IT Hygiene System > Hardware dashboard showing the Overview dashboard memory panel instead of its own.
-  `#9130 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9130>`__ Fixed the agent Configuration view caching the reported configuration for the whole visit with no way to refresh it; added a Refresh control in agent context.
-  `#1586 <https://github.com/wazuh/wazuh-dashboard/issues/1586>`__ Fixed the ``saved-objects:index-patterns`` health check reporting a ``TypeError`` instead of the error that prevented the ``wazuh-events-v5*`` index pattern initialization, caused by passing the internal saved objects repository where a saved objects client was expected.
-  `#9167 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9167>`__ Fixed Vulnerability Detection > Inventory warning that the module was not enabled, and the deploy agent wizard omitting the registration password, when the server reports these settings as native booleans.
-  `#9174 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9174>`__ Fixed the modules with sub tabs rendering an empty view when moving between two tabs that have sub tabs, for example IT Hygiene System > Software, by selecting the first sub tab whenever the ``tabSubView`` query parameter does not match any of the current sub tabs.
-  `#9135 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9135>`__ Fixed ``match_only_text`` fields (e.g. ``file.diff``) being generated as aggregatable and doc-values-backed in known-fields/index-pattern definitions, which don't support either; and stopped offering a sort control on non-aggregatable columns across Discover-style tables, which OpenSearch rejects.
-  `#9177 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9177>`__ Fixed the agent Summary page crashing when pinning Incident Response, and made the pinned application shortcuts honor the agent operating system support.
-  `#9184 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9184>`__ Fixed multiple React console warnings across ``plugins/main``: deprecated ``ReactDOM.render``/``defaultProps`` usage, ``EuiBasicTable``/``EuiButtonGroup`` prop-type mismatches, invalid HTML nesting, missing ``key`` props, ``useDataGrid`` prop leakage onto ``EuiDataGrid``, and a ``NaN`` row count on Discover.
-  `#9230 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9230>`__ Fixed the group **Manage agents** Pending changes hint telling users to click a row, which does not stage it; it now points to the row checkbox, and the apply button reads "Apply 1 change" for a single change.
-  `#9231 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9231>`__ Fixed the agent Configuration > Commands "Command status" field showing the raw ``disabled`` value instead of enabled/disabled.
-  `#9234 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9234>`__ Fixed the group agents table **Go to the agent** action opening an empty page instead of the agent view.
-  `#9235 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9235>`__ Fixed the agent name missing from the breadcrumb in the agent view, its Stats and its Configuration, which left no breadcrumb link to return to the agent.
-  `#9238 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9238>`__ Fixed the group **Manage agents** Pending changes header reading "nothing written yet" after the changes were applied; it now shows no summary when nothing is staged.
-  `#9250 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9250>`__ Fixed the filter badges in the search bar displaying in bold instead of normal font weight.
-  `#9244 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9244>`__ Fixed AI Assistant conversations not being saved for users without write access to the sessions index, and a denied chat request now reports the missing permission instead of a generic error.
-  `#9282 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9282>`__ Fixed screen readers announcing "[object Object]" instead of the value for each stat of the agent details ribbon.
-  `#9284 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9284>`__ Fixed every Wazuh view waiting on extra Server API calls before loading data: ``POST /api/check-stored-api`` reuses the cached login and fetches the cluster info once, and the security platform is requested once.
-  `#9283 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9283>`__ Fixed the missing main landmark and h1 heading in the Wazuh apps, the Overview headings, and vague tab titles such as "Summary".
-  `#9296 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9296>`__ Fixed the ``saved-objects:dashboards`` health check skipping every remaining Wazuh dashboard after one failed write; transient indexer errors are now retried and the check reports the files it could not provision.
-  `#9333 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9333>`__ Fixed the health checks reporting a Server API ``429 Too Many Requests`` as an unreachable API, a missing ``run_as`` or an unknown certificate state: they log a warning and run again about a minute later, and the ``run_as`` state is checked again after a rate limited start.
-  `#9387 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9387>`__ Fixed the **Create token** flyout in the Enrollment tokens app accepting a description with characters the Server API refuses (such as ``&``) and a lifetime over 3650 days: both are now validated and reported under the field.
-  `#9390 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9390>`__ Removed the always-empty Manager, OS version build, OS code name and OS uname columns from the agents CSV export and wrote the group names as plain values.
-  `#9386 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9386>`__ Fixed a removed agent staying pinned in every module, shown as active: the pinned agent is checked against the Server API when a module opens and is unpinned when it is removed.
-  `#9397 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9397>`__ Fixed views that fit in the viewport showing an unnecessary scrollbar while the CTI registration or new release bottom bar is visible; the bar now takes its own space at the end of the page, as in OpenSearch Dashboards.
-  `#9389 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9389>`__ Fixed **Deploy new agent** showing the generated token's expiry in the browser's time zone and locale instead of the dashboard's date format and time zone (``dateFormat``, ``dateFormat:tz``).
-  `#9391 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9391>`__ Fixed the help links of ``Server management`` > ``Settings`` and the agent ``Configuration`` sections opening "Application Not Found" or a missing documentation page.
-  `#9365 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9365>`__ Fixed **Deploy new agent** advising a manager CA file for self-signed certificates when enrolling with a token, which bootstraps the manager CA on its own.
-  `#9400 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9400>`__ Fixed the Dev Tools editor overflowing the page under the CTI registration or new release bottom bar; it now resizes when the bar appears or is dismissed.
-  `#9420 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9420>`__ Fixed the AI Assistant privacy settings and chat help implying that IP addresses and user names are masked with privacy mode off; they now say that Anonymize and the typed-text scan apply only with privacy mode on, while Never send fields are dropped in both modes.
-  `#9448 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9448>`__ Fixed **Edit configuration** being offered to users without permission, which led to "API not reachable"; the button is now disabled and names the missing permissions. Indexer settings now revert a refused change and show a permission message instead of the raw security exception.
-  `#9487 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9487>`__ Fixed the Overview Configuration Assessment and File Integrity Monitoring cards showing a red 0% score and "0 File integrity baselined fleet-wide" with no results; they now say no results were found.
-  `#9488 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9488>`__ Fixed the ``Configuration Assessment`` dashboard in narrow windows: the score shrinks to fit, bar charts keep their bars, and Top 5 tables fit their panels.
-  `#9460 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9460>`__ Fixed the PCI DSS, GDPR, TSC, ISO 27001 and NIS2 requirements charts of the agent dashboards counting a finding once per requirement it carries in each of its requirement bars.
-  `#9484 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9484>`__ Fixed **Deploy new agent** offering a manager CA file path that added ``WAZUH_REGISTRATION_CA``, which the 5.0 agent installer ignores.
-  `#9517 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9517>`__ Fixed module dashboards, inventory and events tables rendering a blank page when a search fails; they now say when the user lacks permission to read the index pattern, or show the error, and the Home **IT Hygiene** card shows the same permission message as the other cards.
-  `#9486 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9486>`__ Fixed the Vulnerability Detection score panel counting entries without a score (negative score, e.g. ``-1``).
-  `#9492 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9492>`__ Fixed ``Server management`` > ``Settings`` showing two **Agents settings** sections, **Top 5 policies** in Configuration Assessment > Inventory listing policy IDs, and screen readers announcing the quick filters as "0 available filters".
-  `#9463 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9463>`__ Fixed the AI Assistant **Save & test** for providers hiding a failed connection test: the result now shows at the top of the panel, no success toast is shown when the test fails, a first provider becomes the default only after its test passes, and hosted endpoints require an API key.
-  `#9493 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9493>`__ Fixed the System inventory panel of the agent page opening the IT Hygiene dashboard instead of System > Hardware.
-  `#9496 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9496>`__ Fixed ``Agents management`` > ``Groups`` leaving the ``agent.conf`` editor open after clicking **Groups** in the breadcrumb.
-  `#9576 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9576>`__ Fixed the Informational findings metric of the Threat Hunting dashboards being almost invisible in dark mode.
-  `#9578 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9578>`__ Removed the ``Count`` legend from single-series dashboard visualizations.
-  `#9649 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9649>`__ Fixed the **Top 5 IOC feed types** of the Home page Malware Detection card being plain text: each type now opens ``CTI Explorer`` > ``IOCs`` filtered to it, scrolled to the IOC table.
-  `#9688 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9688>`__ Fixed browser extensions counted as packages in the **Package types** and **Top 5 installed packages** panels of IT Hygiene > Dashboard.
-  `#9695 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9695>`__ Fixed **Export formatted** in ``Agents management`` > ``Summary`` ignoring the column selector: the CSV now has the columns the table shows, in the same order.
-  `#9694 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9694>`__ Fixed the empty state of the endpoint stats view sending users to the group configuration, which rejects ``stats_report``: it now shows a copyable ``<stats_report>`` block to add inside ``<agent>`` in the agent's local ``ossec.conf``, asks to restart the agent, and says when the first report arrives.
-  `#9698 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9698>`__ Fixed PDF reports including the AI Assistant panel and its conversation when the panel was open.
-  `#9693 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9693>`__ Fixed requests to the server API running with the token of the previous user when the session ended without logging out, which made the Home **Agents by status** card say that no agents are registered.
-  `#9757 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9757>`__ Fixed the CTI activation modal repeatedly asking to reload the page once the session expired: it now stops polling and lets the page go to the login page.
-  `#9753 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9753>`__ Fixed the enrollment settings forced in the configuration file, which broke Advanced settings, and locked their inputs in the deploy agent and enrollment token forms.
-  `#9715 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9715>`__ Fixed the missing fields health check flagging built-in visualizations at startup: the visualizations shared by several dashboards had different definitions, and the check ran before the saved objects were created.
-  `#264 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/264>`__ Fixed the Active responses overview and agent dashboards sharing the same title in the dashboard list.
-  `#9763 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9763>`__ Fixed PDF reports including the CTI registration bar, or the new release bar, at the bottom of the page.
-  `#9786 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9786>`__ Fixed the MITRE ATT&CK views showing deprecated and revoked objects as current: they are hidden by default with a switch to show them, marked in the tables and flyouts, and a revoked object links the one that replaces it.
-  `#9787 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9787>`__ Fixed the sample and mock data to use MITRE ATT&CK v20.1 names and ids: **Defense Evasion** (TA0005) is now **Stealth**, the new **Defense Impairment** tactic holds **T1685**, revoked technique ids are replaced by their successors, and each technique is listed with its own tactics.
-  `#9809 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9809>`__ Fixed **Deploy new agent** showing, to users without the ``enrollment_token:create`` permission, an install command with ``WAZUH_MANAGER_ENDPOINT`` and ``WAZUH_REGISTRATION_PASSWORD`` that a 5.0 agent ignores: the commands are shown only once a token is generated or pasted.
-  `#9811 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9811>`__ Fixed a failed AI Assistant conversation retention change still changing the retention policy: the previous policy is now restored when the existing conversations cannot be moved to the new one.
-  `#1840 <https://github.com/wazuh/wazuh-dashboard/issues/1840>`__ Fixed ``Agents management`` > ``Groups`` showing **Deleted successfully** after a failed group delete, and added a **Retry** button to the "The server API is not available" prompt so views recover once the server API is back.
-  `#9826 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9826>`__ Fixed Agent management > Summary never asking for the package type when upgrading an agent on a Linux distribution the manager cannot map (such as Linux Mint), and removed the ``manager`` search bar suggestion, a field agents no longer have.
-  `#9827 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9827>`__ Fixed the value suggestions of the **Explore agent** search bar disappearing as soon as the user typed: the request sent a query the server API rejected.
-  `#9828 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9828>`__ Fixed the "About API access control" help listing the comms metrics index, which has no agent fields, among the indices for the agent-group DLS filter.
-  `#9835 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9835>`__ Fixed Open in Findings in the MITRE ATT&CK panel of the endpoint page opening the Dashboard tab instead of Findings.


Security analytics
~~~~~~~~~~~~~~~~~~

-  `#7 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/7>`__ Fixed YAML Editor when creating or editing detection rules.
-  `#39 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/39>`__ Fixed detection rule editor causing blank screen.
-  `#487 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/487>`__ Fixed the rule YAML editor asking for a rule name, a field that no longer exists, instead of naming the title under metadata.
-  `#314 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/314>`__ Fixed rule JSON viewer showing the detection field as a YAML string instead of a structured object.
-  `#112 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/112>`__ Fixed data source didn't include data stream aliases for detector creation.
-  `#188 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/188>`__ Fixed decoders form not handling request errors properly.
-  `#195 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/195>`__ Fixed float numbers ending in .0 in the Decoders yaml editor being transformed into integers.
-  `#246 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/246>`__ Fixed detector details failing to load right after detector creation.
-  `#321 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/321>`__ Fixed integration documentation field being truncated in the details view.
-  `#462 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/462>`__ Fixed policy update errors failing silently instead of showing an error toast.
-  `#398 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/398>`__ Fixed duplicate submissions by adding a loading state to create, edit and delete buttons.
-  `#497 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/497>`__ Fixed the side navigation not updating the displayed page after navigating away via the Ruleset management breadcrumb.
-  `#401 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/401>`__ Fixed inconsistent error handling in operations with integrations, filters, decoders, kvdbs, detectors, rules and promotion to show the server error message.
-  `#458 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/458>`__ Fixed the Create rule action in the Integration details Actions menu redirecting to a nonexistent app.
-  `#463 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/463>`__ Fixed promote and policy retrieval/clear errors failing silently instead of showing an error toast.
-  `#490 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/490>`__ Fixed write failures in Ruleset management printing the raw backend authorization exception — the username and its role bindings — in the error toast, and the integration form reporting a failed creation as a failed update.
-  `#502 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/502>`__ Fixed the search box not matching partial text on KVDBs and decoder titles, and unified search, filtering and URL sync across Rules, Decoders and KVDBs.
-  `#521 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/521>`__ Fixed the KVDB form silently dropping a content entry that has a value but no key; the entry now shows Key is required and blocks saving.
-  `#525 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/525>`__ Fixed the create decoder, rule and KVDB forms giving no feedback when no integration is selected; the Integration field now asks to select one when it is left empty, and the YAML editor no longer lists validation errors before the first edit.
-  `#542 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/542>`__ Fixed a decoder the engine rejects for a parser expression printing the engine's whole parser trace in the error toast; the toast now names the field and expression, marks the failing position, and keeps the trace behind Show details.
-  `#539 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/539>`__ Fixed the create integration form marking Category and Author as errors while the title is being typed; a field is now marked only after the user leaves it or tries to submit.
-  `#559 <https://github.com/wazuh/wazuh-dashboard-security-analytics/issues/559>`__ Fixed the decoder editor's Definitions example, which used the ``get_key_in`` helper that 5.0.0 engines no longer load; it now uses ``lookup``.
-  `#9802 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9802>`__ Fixed numbers in the decoder YAML editor: a number such as ``source.port: 30`` no longer gets a schema warning, opening a decoder shows it as ``30`` instead of an ``isLosslessNumber`` object, and editing the YAML no longer saves it as ``["object Object"]``.
-  `#9805 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9805>`__ Fixed the integrations and filters searches in Overview filtering only on Enter; they now filter while typing, like the other ruleset management lists.


Notifications
~~~~~~~~~~~~~

-  `#169 <https://github.com/wazuh/wazuh-dashboard-notifications/issues/169>`__ Fixed the error of a failed test message, which showed the raw response instead of the reason, and explained how to allow a host blocked by the deny list.
-  `#177 <https://github.com/wazuh/wazuh-dashboard-notifications/issues/177>`__ Fixed the help of the Extra arguments field of an active response, which said the value is passed to the executable, and explained that the script reads it from ``wazuh.active_response.extra_arguments`` of the JSON message on STDIN.


Alerting
~~~~~~~~

-  `#21 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/21>`__ Fixed request execution in Extraction Query Editor.
-  `#71 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/71>`__ Fixed duplicated button in Monitors list.
-  `#136 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/136>`__ Fixed misleading index pattern hint in the Create Monitor index field for document level monitors.
-  `#189 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/189>`__ Fixed the empty History chart and the trigger bar errors in the monitor details, and hid the Document column of the alerts when alerting findings are not stored.
-  `#188 <https://github.com/wazuh/wazuh-dashboard-alerting/issues/188>`__ Fixed the Per document and Active Response monitor preview, which listed no document findings.
-  `#9465 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9465>`__ Fixed the "Add trigger" button and other buttons of the monitor form ignoring the first click while a document level query field has focus.


Reporting
~~~~~~~~~

-  `#50 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/50>`__ Fixed invalid date error in report details.
-  `#158 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/158>`__ Fixed request error when generating report for save search on discover.
-  `#104 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/104>`__ Fixed the validation of the notification plugin.
-  `#133 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/133>`__ Fixed custom filter buttons not being rendered in pdf reports.
-  `#226 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/226>`__ Fixed the configured report footer missing from the generated report.
-  `#9445 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9445>`__ Fixed the report success toast closing after 6 seconds, before its Reports link could be clicked.
-  `#9698 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9698>`__ Fixed reports generated with the AI Assistant panel open leaving a blank area where the panel was.
-  `#263 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/263>`__ Fixed on-demand reports from definitions with a relative time range covering the time window of the definition's creation instead of the generation time.
-  `#262 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/262>`__ Fixed CSV reports escaping the dots of the column names.
-  `#264 <https://github.com/wazuh/wazuh-dashboard-reporting/issues/264>`__ Fixed lowercase report trigger labels, the button name in the notification text and the file format not being selected for saved search report definitions.
-  `#9763 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9763>`__ Fixed reports generated with a bottom bar left out of reports, such as the CTI registration bar, ending with a blank band where the bar was.


Security
~~~~~~~~

-  `#1520 <https://github.com/wazuh/wazuh-dashboard/issues/1520>`__ Derive the session cookie ``Secure`` flag from the server protocol.
-  `#787 <https://github.com/wazuh/wazuh-security-dashboards-plugin/issues/787>`__ Use the visible labels as accessible names in the login form.
-  `#9435 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9435>`__ Explain how to change the password of reserved users in the Reset password dialog.
-  `#9449 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9449>`__ Show a sign-in error page when single sign-on fails.

Changelogs
----------

The repository changelogs provide more details about the changes.

Product repositories
^^^^^^^^^^^^^^^^^^^^

-  `wazuh/wazuh <https://github.com/wazuh/wazuh/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer <https://github.com/wazuh/wazuh-indexer/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer-plugins <https://github.com/wazuh/wazuh-indexer-plugins/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer-security-analytics <https://github.com/wazuh/wazuh-indexer-security-analytics/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer-notifications <https://github.com/wazuh/wazuh-indexer-notifications/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer-alerting <https://github.com/wazuh/wazuh-indexer-alerting/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer-reporting <https://github.com/wazuh/wazuh-indexer-reporting/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer-common-utils <https://github.com/wazuh/wazuh-indexer-common-utils/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-indexer-security <https://github.com/wazuh/wazuh-indexer-security/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard <https://github.com/wazuh/wazuh-dashboard/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard-plugins <https://github.com/wazuh/wazuh-dashboard-plugins/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard-security-analytics <https://github.com/wazuh/wazuh-dashboard-security-analytics/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard-notifications <https://github.com/wazuh/wazuh-dashboard-notifications/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard-alerting <https://github.com/wazuh/wazuh-dashboard-alerting/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard-reporting <https://github.com/wazuh/wazuh-dashboard-reporting/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-security-dashboards-plugin <https://github.com/wazuh/wazuh-security-dashboards-plugin/blob/v5.0.0/CHANGELOG.md>`__

Auxiliary repositories
^^^^^^^^^^^^^^^^^^^^^^^

-  `wazuh/wazuh-ansible <https://github.com/wazuh/wazuh-ansible/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-kubernetes <https://github.com/wazuh/wazuh-kubernetes/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-docker <https://github.com/wazuh/wazuh-docker/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-installation-assistant <https://github.com/wazuh/wazuh-installation-assistant/blob/v5.0.0/CHANGELOG.md>`__
-  `wazuh/wazuh-virtual-machines <https://github.com/wazuh/wazuh-virtual-machines/blob/v5.0.0/CHANGELOG.md>`__

-  `wazuh/qa-integration-framework <https://github.com/wazuh/qa-integration-framework/blob/v5.0.0/CHANGELOG.md>`__

-  `wazuh/wazuh-documentation <https://github.com/wazuh/wazuh-documentation/blob/v5.0.0/CHANGELOG.md>`__
