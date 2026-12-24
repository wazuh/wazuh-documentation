.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh 4.10.6 has been released. Check out our release notes to discover the changes and additions of this release.

4.10.6 Release notes - 22 December 2026
=======================================

This section lists the changes in version 4.10.6. Every update of the Wazuh solution is cumulative and includes all enhancements and fixes from previous releases.

What's new
----------

This release includes new features or enhancements as the following:

Wazuh manager
^^^^^^^^^^^^^

-  `#40458 <https://github.com/wazuh/wazuh/pull/40458>`__ Optimized ``wazuh-db`` startup by executing agent schema creation in a single transaction.

Wazuh agent
^^^^^^^^^^^

-  `#41934 <https://github.com/wazuh/wazuh/pull/41934>`__ Added the ``rootcheck.max_pid`` internal option to check PIDs above 32768 in the rootcheck hidden-process check on Linux, up to 4194304. The default stays at 32768.
-  `#41934 <https://github.com/wazuh/wazuh/pull/41934>`__ Changed the agent to report the RHEL base release as the operating system version on Red Hat Enterprise Linux CoreOS nodes of OpenShift 4.19 and earlier, instead of the OpenShift build.
-  `#42064 <https://github.com/wazuh/wazuh/pull/42064>`__ Windows FIM ``report_changes`` now reads files with the same checks as monitored log files. Changes to a file those checks refuse, such as one on a network share, are still reported, without their content.

Other
^^^^^

-  `#41054 <https://github.com/wazuh/wazuh/pull/41054>`__ `#41535 <https://github.com/wazuh/wazuh/pull/41535>`__ Refreshed the framework dependencies, including ``pip``, ``setuptools``, ``wheel``, ``cryptography``, ``PyJWT``, ``PyYAML``, ``starlette``, ``urllib3``, ``requests``, ``Werkzeug``, ``python-multipart``, ``grpcio``, ``protobuf``, ``psutil`` and ``idna``, to address known vulnerabilities and outdated packages.

   .. Corrected from the upstream changelog: #41535 replaced the embedded Python 3.10.21 with 3.12.16 before 4.10.6-rc1, so the entry no longer names 3.10.21.

-  `#41054 <https://github.com/wazuh/wazuh/pull/41054>`__ Updated the Google Cloud dependencies (``google-cloud-storage``, ``google-cloud-core``, ``google-auth`` and ``google-resumable-media``) to releases that no longer rely on the ``pkg_resources`` module removed in ``setuptools`` 82.
-  Updated the embedded Python dependencies ``anyio``, ``certifi``, ``multidict``, ``pyasn1``, ``PyJWT``, ``setuptools``, ``urllib3`` and ``Werkzeug``.
-  `#41535 <https://github.com/wazuh/wazuh/pull/41535>`__ Updated embedded Python from 3.10.19 to 3.12.16, as the 3.10 series has reached end of life. Updated the dependencies without Python 3.12 support for the oldest supported systems (``google-crc32c``, ``grpcio-status`` and ``yarl``, which now requires ``propcache``), and replaced the calls removed or deprecated in Python 3.12 in the framework and API.

   .. Corrected from the upstream changelog: 4.10.5 shipped Python 3.10.19, and the 3.10.21 interpreter from #41054 never shipped in a 4.10 release.

Wazuh dashboard
^^^^^^^^^^^^^^^

-  `#1757 <https://github.com/wazuh/wazuh-dashboard/issues/1757>`__ Bumped Node.js to 22.23.4.

Resolved issues
---------------

This release resolves known issues as the following:

Wazuh manager
^^^^^^^^^^^^^

-  `#41203 <https://github.com/wazuh/wazuh/pull/41203>`__ Hardened the cluster handshake and request queues. The master now rejects the reserved worker node name ``master``, and a request that fails unexpectedly in the cluster request queues is discarded instead of stopping ``wazuh-clusterd``.
-  `#40792 <https://github.com/wazuh/wazuh/pull/40792>`__ Fixed the configuration upload validation to also apply the ``upload_configuration.remote_commands`` setting to the ``prefilter_cmd`` option of the ``syscheck`` section.
-  `#41242 <https://github.com/wazuh/wazuh/pull/41242>`__ Fixed ``wazuh-csyslogd`` forwarding alert fields to the ``splunk`` and ``cef`` outputs without neutralizing the characters that delimit fields in those formats. A ``splunk`` value that ends in an odd number of backslashes is now sent with one more, which a receiver using the default ``KV_MODE=auto`` keeps in the value.
-  `#41272 <https://github.com/wazuh/wazuh/pull/41272>`__ Fixed ``wazuh-analysisd`` sending active responses for Windows events whose ``win.eventdata.ipAddress`` or ``win.eventdata.destinationIp`` is in the ``white_list``, which let the agent block that address. As with ``srcip``, no active response is sent for these events, whatever its command. The ``::ffff:`` prefix of an IPv4-mapped address is now removed regardless of case before checking the lists.
-  `#41204 <https://github.com/wazuh/wazuh/pull/41204>`__ Fixed ``wazuh-maild`` and ``wazuh-monitord`` ending an email notification early when its text or subject contained a line with a single dot.
-  `#40726 <https://github.com/wazuh/wazuh/pull/40726>`__ Fixed the validation of the configuration uploaded through ``PUT /manager/configuration`` and ``PUT /cluster/{node_id}/configuration`` so that it handles comments, escaped markup and namespaces the way the daemons do.
-  `#41245 <https://github.com/wazuh/wazuh/pull/41245>`__ Fixed ``wazuh-maild`` stopping when an alert's text contained lines that start with ``** Alert``, which ``wazuh-analysisd`` wrote to ``alerts.log`` as the start of new alerts.
-  `#41273 <https://github.com/wazuh/wazuh/pull/41273>`__ Fixed ``wazuh-maild`` stopping on an alert whose location starts with ``>``, and cutting the alert subject and location one character short when a ``>`` without ``-`` preceded the ``->`` separator.
-  `#41511 <https://github.com/wazuh/wazuh/pull/41511>`__ Added type validation for the ``path`` and ``index`` fields of FIM synchronization entries in ``wazuh-db``.
-  `#41937 <https://github.com/wazuh/wazuh/pull/41937>`__ Fixed the ``report_changes`` snapshot following symbolic links and accepting non-regular files on UNIX systems.
-  `#42007 <https://github.com/wazuh/wazuh/pull/42007>`__ Fixed the ``report_changes`` snapshot following directory symbolic links in the monitored path on UNIX systems.
-  `#41937 <https://github.com/wazuh/wazuh/pull/41937>`__ Fixed an out-of-bounds read and write in the ``report_changes`` diff of ``wazuh-syscheckd``.
-  `#41409 <https://github.com/wazuh/wazuh/pull/41409>`__ Fixed ``wazuh-remoted`` not releasing the agent data it replaced on each agent startup message, and bounded the stored version.
-  `#41408 <https://github.com/wazuh/wazuh/pull/41408>`__ Hardened the validation of the network inventory data in ``wazuh-analysisd``.
-  Fixed ``wazuh-clusterd`` accepting divided messages and large frames from a peer that had not proven the cluster key, and copying the whole accumulated message on every received chunk, which let a connection without the key make the master hold large amounts of memory and stop serving workers and ``cluster_control``. The connection is now closed at the header of a divided message or of a frame larger than 10 MiB received before the peer proves the key, or of a divided chunk larger than 10 MiB. The payload buffer grows as data arrives instead of being allocated from the size in the header, and the chunks are accumulated in place.
-  `#41602 <https://github.com/wazuh/wazuh/pull/41602>`__ Fixed ``wazuh-integratord`` writing the alert location, rule ID and rule description unfiltered to the alert file of integrations that do not use the JSON alert format. These fields now get the same character filtering as the alert log.
-  `#41738 <https://github.com/wazuh/wazuh/pull/41738>`__ Fixed ``wazuh-reportd`` processing no alerts when reading them from a pipe or FIFO on stdin.
-  `#41704 <https://github.com/wazuh/wazuh/pull/41704>`__ Fixed the regex engine keeping the capture positions of an abandoned match attempt, which could return a capture that ends before it starts.
-  `#41394 <https://github.com/wazuh/wazuh/pull/41394>`__ Hardened how the vulnerability scanner processes syscollector delta and synchronization messages.
-  `#41929 <https://github.com/wazuh/wazuh/pull/41929>`__ Fixed a root-level OS command injection in the rootcheck promiscuous-interface check.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed ``wazuh-analysisd`` writing diff files outside ``queue/diff`` when a syslog hostname contains path separators or dot segments.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed the removal of an agent's diff directory following path separators or dot segments in the agent name.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed ``wazuh-remoted`` leaking memory on keepalives that repeat the OS, IP or ``merged.mg`` records.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Widened the multigroup hash to 32 characters so that two group sets cannot share a multigroup directory. On the first start, ``wazuh-db`` upgrades the global database to version 8 and ``wazuh-remoted`` recreates the multigroup directories with the new names.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed HTTPS downloads, including the vulnerability feed, disabling peer verification when no CA bundle is found. They now fail instead, and ``/etc/ssl/ca-bundle.pem`` (SLES, openSUSE) is looked up.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed the cluster and the API reading group configuration files from a ``group_id`` that is not a valid group name or that resolves outside the shared directory.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed cluster workers applying excluded files, such as ``ossec.conf``, pushed by the master.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed the cluster master deleting files named by a peer in the file reception handlers.
-  `#42159 <https://github.com/wazuh/wazuh/pull/42159>`__ Fixed the pre-decoder reading past the end of a syslog line that ends at the closing bracket of its ``[ID n facility.severity]`` tag, and dropping the first character of the log when no space follows the tag.
-  `#42159 <https://github.com/wazuh/wazuh/pull/42159>`__ Fixed the pre-decoder reading past the end of a line made of a Suricata timestamp and a single space.
-  `#42341 <https://github.com/wazuh/wazuh/pull/42341>`__ Fixed the manager start sometimes succeeding with ``use_password`` enabled and an empty ``authd.pass``, which left every daemon running except ``wazuh-authd``. ``wazuh-authd`` now checks the file before going to the background, so the start fails at once instead of after 60 seconds or not at all.
-  `#42519 <https://github.com/wazuh/wazuh/issues/42519>`__ Fixed the API answering 417 to a request body over ``max_upload_size`` when the request carried ``Expect: 100-continue``. It is now refused with 413 and a message that names the limit, which the API log also records.

   .. Corrected from the upstream changelog: the 500 answer and the 417 sent before reading the body came from #39743 in 4.10.6-rc1 and never shipped. 4.10.5 answered 413, or 417 after reading the body when the request carried Expect.

.. Dropped from the upstream changelog: https://github.com/wazuh/wazuh/pull/42406 hid a StarletteDeprecationWarning that only 4.10.6-rc1 printed, after #41054 updated starlette to 1.3.1. 4.10.5 shipped starlette 0.49.1, which did not print it.

Wazuh agent
^^^^^^^^^^^

-  `#39017 <https://github.com/wazuh/wazuh/pull/39017>`__ Fixed AWS Inspector wodle not collecting findings after AWS retired the Classic API.
-  `#41969 <https://github.com/wazuh/wazuh/pull/41969>`__ Fixed ``wazuh-logcollector`` following symbolic links and junctions on a monitored path, and opening FIFOs and other non-regular files, without validating them first, on every supported platform.
-  `#41929 <https://github.com/wazuh/wazuh/pull/41929>`__ Fixed a root-level OS command injection in the rootcheck promiscuous-interface check.
-  `#41934 <https://github.com/wazuh/wazuh/pull/41934>`__ Fixed the rootcheck hidden-port check being skipped on Linux hosts without ``netstat``, such as a default RHEL 9 install.
-  `#41934 <https://github.com/wazuh/wazuh/pull/41934>`__ Fixed the rootcheck hidden-process check taking hours and filling the agent's memory limit on Linux hosts with many threads.
-  `#41937 <https://github.com/wazuh/wazuh/pull/41937>`__ Fixed the ``report_changes`` snapshot following symbolic links and accepting non-regular files on UNIX systems.
-  `#42007 <https://github.com/wazuh/wazuh/pull/42007>`__ Fixed the ``report_changes`` snapshot following directory symbolic links in the monitored path on UNIX systems.
-  `#42064 <https://github.com/wazuh/wazuh/pull/42064>`__ Fixed Windows FIM following junctions, symbolic links and volume mount points found below a monitored directory.
-  `#41937 <https://github.com/wazuh/wazuh/pull/41937>`__ Fixed an out-of-bounds read and write in the ``report_changes`` diff of ``wazuh-syscheckd``.
-  `#41924 <https://github.com/wazuh/wazuh/pull/41924>`__ Fixed the Windows agent installer failing on hosts without VBScript.
-  `#42047 <https://github.com/wazuh/wazuh/pull/42047>`__ Hardened the permissions of the Windows agent data and log directories.
-  `#41934 <https://github.com/wazuh/wazuh/pull/41934>`__ Fixed Syscollector reporting no network inventory on Linux while an IPv4 address carries a label other than ``<interface>`` or ``<interface>:<suffix>``, such as keepalived's ``label vip``, and reporting the address under the wrong interface when its label is another interface's name.
-  `#41935 <https://github.com/wazuh/wazuh/pull/41935>`__ Fixed active responses acting on source IPs written in non-standard notation.
-  `#41935 <https://github.com/wazuh/wazuh/pull/41935>`__ Fixed active responses on AIX and Windows blocking or unblocking more addresses than the source IP.
-  `#41943 <https://github.com/wazuh/wazuh/pull/41943>`__ Fixed a stack buffer overflow in the Windows agent when reading ``snort-full`` logs.
-  `#41927 <https://github.com/wazuh/wazuh/pull/41927>`__ Hardened how the agent handles requests received from the manager.
-  `#41962 <https://github.com/wazuh/wazuh/pull/41962>`__ Fixed the agent upgrade module accepting ``write`` commands with no ``buffer`` or with a ``length`` that does not match the decoded data.
-  `#41962 <https://github.com/wazuh/wazuh/pull/41962>`__ Fixed FIM and Syscollector synchronization skipping the entries of a range whose limits contain a single quote.
-  `#41964 <https://github.com/wazuh/wazuh/pull/41964>`__ Fixed ``wazuh-modulesd`` crashing on a malformed legacy Berkeley DB RPM package record.
-  `#41960 <https://github.com/wazuh/wazuh/pull/41960>`__ Fixed one-byte buffer overflows in whodata, logcollector and FIM config parsing.
-  `#41975 <https://github.com/wazuh/wazuh/pull/41975>`__ Fixed ``wazuh-logcollector`` skipping a line each time a read stopped at the ``logcollector.max_lines`` limit.
-  `#41975 <https://github.com/wazuh/wazuh/pull/41975>`__ Fixed ``wazuh-logcollector`` memory usage growing with the length of a line read with the ``multi-line-regex`` format.
-  `#41975 <https://github.com/wazuh/wazuh/pull/41975>`__ Fixed ``wazuh-logcollector`` reading files that contain NUL bytes again from the start, and sending their events again, after every agent restart.
-  `#41975 <https://github.com/wazuh/wazuh/pull/41975>`__ Fixed ``wazuh-logcollector`` losing the read positions of all monitored files when its status file grew past 64 KiB.
-  `#41975 <https://github.com/wazuh/wazuh/pull/41975>`__ Fixed the Windows agent reading UTF-16 log files again from the start, and sending their events again, after every restart.
-  `#41975 <https://github.com/wazuh/wazuh/pull/41975>`__ Fixed ``wazuh-logcollector`` dropping a later line after a line longer than the maximum message size in the ``json``, ``multi-line``, ``syslog`` and UTF-16 readers.

RESTful API
^^^^^^^^^^^

-  `#39917 <https://github.com/wazuh/wazuh/pull/39917>`__ Fixed ``wazuh-apid`` staying alive without its PID file when it receives ``SIGTERM`` during startup.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed ``run_as`` authorization-context regex rules matching values that only start like the expected one, accepting malformed regular expressions, and letting a regex key of a dictionary rule satisfy another key.
-  `#41908 <https://github.com/wazuh/wazuh/pull/41908>`__ Fixed ``cluster.key`` and cloud and integration credentials being returned to users without the update permission over the answering node in the manager, cluster, agent and group configuration endpoints.

Wazuh dashboard
^^^^^^^^^^^^^^^

-  `#9143 <https://github.com/wazuh/wazuh-dashboard-plugins/pull/9143>`__ Fixed override of Server API authorization header.
-  `#9621 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9621>`__ Fixed an error screen shown before the login page when the session expired.
-  `#9728 <https://github.com/wazuh/wazuh-dashboard-plugins/issues/9728>`__ Fixed the validation of visualization images in module reports.

Changelogs
----------

The repository changelogs provide more details about the changes.

Product repositories
^^^^^^^^^^^^^^^^^^^^

-  `wazuh/wazuh <https://github.com/wazuh/wazuh/blob/v4.10.6/CHANGELOG.md>`__
-  `wazuh/wazuh-dashboard-plugins <https://github.com/wazuh/wazuh-dashboard-plugins/blob/v4.10.6/CHANGELOG.md>`__

Auxiliary repositories
^^^^^^^^^^^^^^^^^^^^^^

-  `wazuh/wazuh-ansible <https://github.com/wazuh/wazuh-ansible/blob/v4.10.6/CHANGELOG.md>`__
-  `wazuh/wazuh-kubernetes <https://github.com/wazuh/wazuh-kubernetes/blob/v4.10.6/CHANGELOG.md>`__
-  `wazuh/wazuh-puppet <https://github.com/wazuh/wazuh-puppet/blob/v4.10.6/CHANGELOG.md>`__
-  `wazuh/wazuh-docker <https://github.com/wazuh/wazuh-docker/blob/v4.10.6/CHANGELOG.md>`__

-  `wazuh/qa-integration-framework <https://github.com/wazuh/qa-integration-framework/blob/v4.10.6/CHANGELOG.md>`__

-  `wazuh/wazuh-documentation <https://github.com/wazuh/wazuh-documentation/blob/v4.10.6/CHANGELOG.md>`__