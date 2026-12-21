.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh 4.14.12 has been released. Check out our release notes to discover the changes and additions of this release.

4.14.12 Release notes - 21 December 2026
========================================

This section lists the changes in version 4.14.12. Every update of the Wazuh solution is cumulative and includes all enhancements and fixes from previous releases.

What's new
----------

This release includes new features or enhancements as the following:

Wazuh manager
^^^^^^^^^^^^^

-  `#41249 <https://github.com/wazuh/wazuh/pull/41249>`__ Removed static-RSA key exchange from the default TLS cipher list of ``wazuh-authd`` (``<ciphers>`` now ends in ``!kRSA:@STRENGTH``), so enrollment over TLS 1.2 always uses an ephemeral key exchange. Existing installations keep their ``ossec.conf`` value and need to update it by hand.
-  `#41287 <https://github.com/wazuh/wazuh/pull/41287>`__ ``wazuh-apid`` now ignores the ``drop_privileges`` API configuration option and always runs as the ``wazuh`` user unless it is started with ``-r``, and logs a warning when the option is set in ``api.yaml``. At startup, it returns to the ``wazuh`` user the rotated API log directories and ``security.yaml`` that an API run as root created.
-  `#41840 <https://github.com/wazuh/wazuh/pull/41840>`__ The Azure Storage ``<path>`` option now accepts date fields, such as ``%Y%m%d/``, to list only the folders in the time window instead of the whole container.
-  `#41840 <https://github.com/wazuh/wazuh/pull/41840>`__ The Azure Storage ``<container>`` block now has the ``<path_lookback>`` and ``<path_max_folders>`` options to limit the date folders listed.
-  `#41840 <https://github.com/wazuh/wazuh/pull/41840>`__ An existing Azure Storage ``<path>`` with a literal ``%`` before ``Y``, ``y``, ``m``, ``d``, ``j``, ``H`` or ``%`` now needs it written as ``%%``.

Ruleset
^^^^^^^

-  `#42490 <https://github.com/wazuh/wazuh/pull/42490>`__ Added rules for the exploitation of NemesIIS (CVE-2026-142748) in IIS and ASP.NET and for the activity after it: NemesIIS URL markers in the IIS W3C log, ``w3wp.exe`` starting a shell, discovery tool or ``vbc.exe`` (Sysmon event 1 and event 4688), and reads of the ASP.NET machine keys.

Other
^^^^^

-  `#41454 <https://github.com/wazuh/wazuh/pull/41454>`__ Updated the embedded Python dependencies ``anyio``, ``certifi``, ``multidict``, ``pyasn1``, ``PyJWT``, ``setuptools``, ``urllib3`` and ``Werkzeug``.

   .. Corrected from the upstream changelog: the entry has no reference, so the bullet cites #41454, the pull request that added it.

Resolved issues
---------------

This release resolves known issues as the following:

Wazuh manager
^^^^^^^^^^^^^

-  `#41499 <https://github.com/wazuh/wazuh/pull/41499>`__ Fixed ``wazuh-integratord`` writing integration credentials to ``ossec.log``. The configured hook URL, its path and the API key are masked in the output of an integration script, the errors for a script that cannot be executed or exits abnormally no longer include its arguments, and a script that fails without output no longer logs the output of the previous integration.
-  `#41201 <https://github.com/wazuh/wazuh/pull/41201>`__ Hardened the cluster handshake and request queues. The master now rejects the reserved worker node name ``master``, and a request that fails unexpectedly in the cluster request queues is discarded instead of stopping ``wazuh-clusterd``.
-  `#41297 <https://github.com/wazuh/wazuh/pull/41297>`__ Fixed ``wazuh-remoted`` releasing the statistics of inactive agents without synchronizing with the threads that update them.
-  `#41400 <https://github.com/wazuh/wazuh/pull/41400>`__ Fixed ``wazuh-remoted`` not releasing the agent version it replaced on each agent startup message and using the stored version after an agent shutdown message released it. The stored version is now bounded.
-  `#41235 <https://github.com/wazuh/wazuh/pull/41235>`__ Fixed ``wazuh-csyslogd`` forwarding alert fields to the ``splunk`` and ``cef`` outputs without neutralizing the characters that delimit fields in those formats. A ``splunk`` value that ends in an odd number of backslashes is now sent with one more, which a receiver using the default ``KV_MODE=auto`` keeps in the value.
-  `#41298 <https://github.com/wazuh/wazuh/pull/41298>`__ Fixed ``wazuh-analysisd`` releasing the statistics of inactive agents without synchronizing with the threads that update them.
-  `#41261 <https://github.com/wazuh/wazuh/pull/41261>`__ Fixed ``wazuh-analysisd`` sending active responses for Windows events whose ``win.eventdata.ipAddress`` or ``win.eventdata.destinationIp`` is in the ``white_list``, which let the agent block that address. As with ``srcip``, no active response is sent for these events, whatever its command. The ``::ffff:`` prefix of an IPv4-mapped address is now removed regardless of case before checking the lists.
-  `#41176 <https://github.com/wazuh/wazuh/pull/41176>`__ Fixed ``wazuh-maild`` and ``wazuh-monitord`` ending an email notification early when its text or subject contained a line with a single dot.
-  `#41595 <https://github.com/wazuh/wazuh/pull/41595>`__ Fixed daemons left outside the systemd service cgroups after a reload on systemd 237 and older.
-  `#41237 <https://github.com/wazuh/wazuh/pull/41237>`__ Fixed ``wazuh-maild`` stopping when an alert's text contained lines that start with ``** Alert``, which ``wazuh-analysisd`` wrote to ``alerts.log`` as the start of new alerts.
-  `#41265 <https://github.com/wazuh/wazuh/pull/41265>`__ Fixed ``wazuh-maild`` stopping on an alert whose location starts with ``>``, and cutting the alert subject and location one character short when a ``>`` without ``-`` preceded the ``->`` separator.
-  `#41519 <https://github.com/wazuh/wazuh/pull/41519>`__ Fixed the typo "Succsessful" in the description of the Amazon Security Lake rule for successful Route 53 DNS requests (99080).
-  `#41406 <https://github.com/wazuh/wazuh/pull/41406>`__ Hardened the validation of the network inventory data in ``wazuh-analysisd``.
-  `#41542 <https://github.com/wazuh/wazuh/pull/41542>`__ Fixed ``wazuh-modulesd`` logging the expected retries of the indexer connector queues of the inventory and vulnerability states as warnings or errors: after a ``409``, ``413`` or ``429`` answer from the indexer, and when the queue stops. A ``409`` or ``429`` that persists for a minute is still reported, with the reason given by the indexer.
-  `#41388 <https://github.com/wazuh/wazuh/pull/41388>`__ Hardened how the vulnerability scanner processes syscollector deltas.
-  `#41510 <https://github.com/wazuh/wazuh/pull/41510>`__ Fixed ``wazuh-modulesd`` occasionally exiting right after it starts on systems with glibc older than 2.34, which left ``wazuh-clusterd`` stopped after a manager restart.
-  `#41543 <https://github.com/wazuh/wazuh/pull/41543>`__ Fixed the vulnerability scanner filling the disk with the local mirror of the detections (``queue/indexer/db``) when ``index-status`` is ``no``, as it has to be with the indexer disabled. The mirror is no longer kept in that case, an existing one is removed, and enabling the indexing again triggers a re-scan of the agents, including the disconnected ones.
-  `#41287 <https://github.com/wazuh/wazuh/pull/41287>`__ Fixed ``wazuh-apid`` and ``wazuh-clusterd`` keeping the supplementary groups of the process that started them, such as ``root``, after switching to the ``wazuh`` user.
-  `#41829 <https://github.com/wazuh/wazuh/pull/41829>`__ Fixed ``wazuh-control`` refusing to start, stop or report the status of the manager after a reboot when its old start lock held the PID of another process.
-  `#41840 <https://github.com/wazuh/wazuh/pull/41840>`__ Fixed the Azure Storage integration skipping every blob under a ``<path>`` of more than one folder. Without ``<time_offset>``, the first run after upgrading sends the blobs skipped since the block started.
-  `#41889 <https://github.com/wazuh/wazuh/pull/41889>`__ Fixed ``wazuh-logcollector`` not sending anything to an output target, ``agent`` included, after some restarts when several targets are configured. A target whose name shared a hash bucket with another one got no sender thread, so its queue filled up and its logs were dropped.
-  `#41912 <https://github.com/wazuh/wazuh/pull/41912>`__ Fixed the vulnerability scanner treating Windows, macOS (pkg, macports) and Snap package versions made only of numbers and dots as different when they differ only in trailing zeros, such as Firefox ``157.0`` against ``157.0.0``. Such packages were reported as vulnerable to CVEs fixed in their installed version, and missed when they matched an affected version or range limit written with a different number of zeros.
-  `#41884 <https://github.com/wazuh/wazuh/pull/41884>`__ Fixed the ``gcp-bucket`` and Azure Storage integrations loading each blob whole into memory.
-  `#41938 <https://github.com/wazuh/wazuh/pull/41938>`__ Fixed ``wazuh-logcollector`` sending a log without its ``<out_format>`` when the formatted log was too long. The log is now cut to fit, and the rest of the format is kept.

Wazuh agent
^^^^^^^^^^^

-  `#41323 <https://github.com/wazuh/wazuh/pull/41323>`__ Fixed the agent package uninstall leaving the service enabled for a later reinstall.
-  `#41740 <https://github.com/wazuh/wazuh/issues/41740>`__ Fixed the agent package uninstall check ignoring the ``agent_config`` filters of the shared ``agent.conf``.
-  `#41595 <https://github.com/wazuh/wazuh/pull/41595>`__ Fixed daemons left outside the systemd service cgroups after a reload on systemd 237 and older.
-  `#41812 <https://github.com/wazuh/wazuh/pull/41812>`__ Fixed the Windows agent installer failing on hosts without VBScript.
-  `#41890 <https://github.com/wazuh/wazuh/pull/41890>`__ Fixed the Windows agent uninstall leaving files and pending active response blocks behind.
-  `#41248 <https://github.com/wazuh/wazuh/pull/41248>`__ Hardened the FIM database search for the entries stored under a removed path.
-  `#41617 <https://github.com/wazuh/wazuh/pull/41617>`__ Fixed FIM who-data permanently falling back to real-time when audit 4.0.4 or later leaves a stale socket behind.
-  `#41414 <https://github.com/wazuh/wazuh/pull/41414>`__ Hardened how rootcheck reads files during the system scan.
-  `#41836 <https://github.com/wazuh/wazuh/pull/41836>`__ Fixed rootcheck reporting TCP port 55555 as hidden on macOS agents. The port check now skips the TCP ports that the macOS kernel reserves and refuses to bind.
-  `#41300 <https://github.com/wazuh/wazuh/pull/41300>`__ Hardened how ``wazuh-logcollector`` writes its state file.
-  `#41572 <https://github.com/wazuh/wazuh/pull/41572>`__ Hardened how FIM updates the directories expanded from wildcard ``<directories>`` entries.
-  `#41216 <https://github.com/wazuh/wazuh/pull/41216>`__ Fixed FIM on Windows skipping the files under any drive-root folder whose name starts with ``$Recycle.Bin``, not only the recycle bin itself.
-  `#41514 <https://github.com/wazuh/wazuh/pull/41514>`__ Fixed Syscollector logging a false warning when stopped during a long scan.
-  `#41830 <https://github.com/wazuh/wazuh/pull/41830>`__ Fixed the Windows hotfix inventory listing failed updates and updates that are staged or pending a reboot.
-  `#41830 <https://github.com/wazuh/wazuh/pull/41830>`__ Fixed the Windows hotfix inventory listing cumulative updates removed outside Windows Update on Windows 11 24H2 and later.
-  `#41830 <https://github.com/wazuh/wazuh/pull/41830>`__ Fixed the Windows hotfix inventory listing .NET Framework 4.0 updates on Windows 8 and later.
-  `#41307 <https://github.com/wazuh/wazuh/pull/41307>`__ Fixed ``wazuh-logcollector`` keeping the leading tab and indentation of the continuation lines of a multi-line ``postgresql_log`` message.
-  `#41344 <https://github.com/wazuh/wazuh/pull/41344>`__ Fixed high CPU usage of the Linux users and groups inventory on hosts with many accounts.
-  `#41344 <https://github.com/wazuh/wazuh/pull/41344>`__ Fixed the Linux groups inventory reporting no members for groups with a long member list.
-  `#41792 <https://github.com/wazuh/wazuh/pull/41792>`__ Fixed Syscollector missing per-user and 32-bit Python packages on Windows.
-  `#41925 <https://github.com/wazuh/wazuh/pull/41925>`__ Fixed Syscollector missing globally installed scoped npm packages (``@scope/name``).
-  `#41333 <https://github.com/wazuh/wazuh/pull/41333>`__ Fixed ``wazuh-logcollector`` silently discarding, in ``mysql_log``, the MySQL 5.7+ general log, the MariaDB error log, the MySQL 5.x and MariaDB lines written before 10:00, and the general log lines that share their second with the previous one.
-  `#41531 <https://github.com/wazuh/wazuh/pull/41531>`__ Fixed the CIS-CAT module on Linux and Unix stopping its evaluations until ``wazuh-modulesd`` was restarted.
-  `#41569 <https://github.com/wazuh/wazuh/pull/41569>`__ Fixed the CPU name being reported empty on arm64 and POWER Linux agents.
-  `#41889 <https://github.com/wazuh/wazuh/pull/41889>`__ Fixed ``wazuh-logcollector`` not sending anything to an output target, ``agent`` included, after some restarts when several targets are configured. A target whose name shared a hash bucket with another one got no sender thread, so its queue filled up and its logs were dropped.
-  `#41579 <https://github.com/wazuh/wazuh/pull/41579>`__ Fixed high CPU and memory usage of the Linux network inventory on hosts with a large IPv4 routing table.
-  `#41579 <https://github.com/wazuh/wazuh/pull/41579>`__ Fixed the agent listing every network interface about once a minute to resolve the host IP when no log output format uses ``$(host_ip)``.
-  `#41579 <https://github.com/wazuh/wazuh/pull/41579>`__ Fixed 32-bit Linux agents reporting no network inventory when a route's gateway ends in 128 or higher.
-  `#41564 <https://github.com/wazuh/wazuh/pull/41564>`__ Fixed the MS Graph module applying ``only_future_events`` only to the first tenant it scanned after a start, and the MS Graph and Office 365 modules sending the same events again at every scan while the API returned a URL out of the configured host.
-  `#41674 <https://github.com/wazuh/wazuh/pull/41674>`__ Fixed the AWS module logging a missing ``boto3`` module as an unknown error. It now exits with code 4 and logs that ``boto3`` is required.
-  `#41510 <https://github.com/wazuh/wazuh/pull/41510>`__ Fixed ``wazuh-modulesd`` occasionally exiting right after it starts on Linux systems with glibc older than 2.34.
-  `#41694 <https://github.com/wazuh/wazuh/pull/41694>`__ Hardened how FIM creates its Auditd health check and plugin configuration files.
-  `#41606 <https://github.com/wazuh/wazuh/pull/41606>`__ Fixed remote upgrades ending as ``Timeout`` on Windows agents with only PowerShell 2.0, such as Windows 7 SP1 without WMF 3.0 or later.
-  `#41829 <https://github.com/wazuh/wazuh/pull/41829>`__ Fixed ``wazuh-control`` leaving agent daemons stopped when a reload took more than 45 s, running a second instance of a daemon when a restart arrived during a reload, and refusing to start, stop or report the status after a reboot when its old start lock held the PID of another process.
-  `#41875 <https://github.com/wazuh/wazuh/pull/41875>`__ Fixed ``wazuh-logcollector`` reporting a message as not sent when it reconnected to a ``<socket>`` output and sent it again successfully. It logged ``Cannot send message to socket``, sent that event to the manager and counted the message as dropped in its statistics.
-  `#41898 <https://github.com/wazuh/wazuh/pull/41898>`__ Fixed FIM who-data on Windows rewriting the SACL of every file and folder under a monitored directory each time an event made it rescan the directory, which made Windows Search re-index them.
-  `#41938 <https://github.com/wazuh/wazuh/pull/41938>`__ Fixed ``wazuh-logcollector`` sending a log without its ``<out_format>`` when the formatted log was too long. The log is now cut to fit, and the rest of the format is kept.

Ruleset
^^^^^^^

-  `#41589 <https://github.com/wazuh/wazuh/pull/41589>`__ Fixed SCA checks that failed compliant hosts or passed non-compliant ones: ``compare =<`` evaluated as equality in the CentOS 8, 9 and 10 and Oracle Linux 9 and 10 policies, the mail transfer agent local-only check inverted in 10 RHEL-family policies, the bootloader ``audit=1`` and ``audit_backlog_limit`` checks reading ``/etc/default/grub`` in the Debian 12, Debian 13 and Ubuntu 22.04 policies, and the sudo authentication timeout check failing compliant values in the Debian 12 and 13 policies.
-  `#41169 <https://github.com/wazuh/wazuh/pull/41169>`__ Fixed the "Ensure sudo is installed." check passing when sudo is not installed and failing on aarch64 in the AlmaLinux 8, 9 and 10, Amazon Linux 2023, CentOS 8, 9 and 10, and Oracle Linux 9 and 10 SCA policies. The check now queries the local rpm database instead of ``dnf``.
-  `#41653 <https://github.com/wazuh/wazuh/pull/41653>`__ Fixed the snort decoder not decoding the Snort ``id``, ``srcip`` or ``dstip`` of alerts about IPv6 traffic, so ignored Snort ids raised level 8 alerts, and cutting the last octet of an IPv4 ``dstip`` without a port.

Wazuh dashboard
^^^^^^^^^^^^^^^

-  `#9626 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9626>`__ Fixed module dashboards loading blank, with an empty ``manager.name`` filter, when opened right after logging in.
-  `#9624 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9624>`__ Fixed the XML editor of the rules, decoders and configuration files requesting a missing snippets file and throwing an error in the browser.

Changelogs
----------

The repository changelogs provide more details about the changes.

Product repositories
^^^^^^^^^^^^^^^^^^^^

-  `wazuh/wazuh <https://github.com/wazuh/wazuh/blob/v4.14.12/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard-plugins <https://github.com/wazuh/wazuh-dashboard-plugins/blob/v4.14.12/CHANGELOG.md>`__

Auxiliary repositories
^^^^^^^^^^^^^^^^^^^^^^

-  `wazuh/wazuh-ansible <https://github.com/wazuh/wazuh-ansible/blob/v4.14.12/CHANGELOG.md>`__
-  `wazuh/wazuh-kubernetes <https://github.com/wazuh/wazuh-kubernetes/blob/v4.14.12/CHANGELOG.md>`__
-  `wazuh/wazuh-puppet <https://github.com/wazuh/wazuh-puppet/blob/v4.14.12/CHANGELOG.md>`__
-  `wazuh/wazuh-docker <https://github.com/wazuh/wazuh-docker/blob/v4.14.12/CHANGELOG.md>`__

-  `wazuh/qa-integration-framework <https://github.com/wazuh/qa-integration-framework/blob/v4.14.12/CHANGELOG.md>`__

-  `wazuh/wazuh-documentation <https://github.com/wazuh/wazuh-documentation/blob/v4.14.12/CHANGELOG.md>`__