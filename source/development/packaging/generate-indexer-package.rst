.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Build the Wazuh indexer DEB, RPM, or tarball package with the builder script, stage by stage.

Wazuh indexer
=============

The Wazuh indexer package bundles the OpenSearch fork, the Wazuh plugins, the CTI snapshots, and a standalone Wazuh engine. The builder in ``<WAZUH_INDEXER_REPO>/build-scripts/builder/`` runs every step in a container. It builds these combinations:

+---------------------------+--------------------+
| Distribution              | Architectures      |
+===========================+====================+
| ``deb``, ``rpm``, ``tar`` | ``x64``, ``arm64`` |
+---------------------------+--------------------+

Prerequisites
-------------

-  Docker, with ``docker compose`` or the standalone ``docker-compose``.
-  At least 8 GB of RAM and 4 CPU cores.
-  A user with UID 1000 to clone the repository and run ``builder.sh``. The builder container runs as UID and GID 1000 and writes into the repository tree, which it mounts as its home directory. With any other owner, the build stops at ``wazuh-indexer-security`` with ``AccessDeniedException: /home/wazuh-indexer/.m2``.
-  A clean tree. A fresh clone is clean. To clean an existing tree, run ``<WAZUH_INDEXER_REPO>/gradlew -p <WAZUH_INDEXER_REPO> clean``, which needs a JDK on the host.
-  A Wazuh engine tarball, built from the wazuh repository.

Build the engine tarball from the wazuh repository at the matching tag. The script runs pip on the host after the build, so run it from a Python virtual environment:

.. code-block:: console
   :emphasize-lines: 2, 3, 4

   # apt install python3-venv
   $ python3 -m venv <WORK_DIR>/venv
   $ . <WORK_DIR>/venv/bin/activate
   $ <WAZUH_REPO>/src/engine/standalone/generate_package.sh -a amd64 -s <WORK_DIR>

The script writes ``wazuh-engine-<VERSION>-linux-<ARCH>.tar.gz``, for example ``wazuh-engine-|WAZUH_CURRENT|-linux-amd64.tar.gz``. Keep that name: the assembly finds the tarball by the pattern ``wazuh-engine-*-linux-<amd64|arm64>.tar.gz``.

Build the package
-----------------

Run ``builder.sh`` from its own directory. It refuses to run from anywhere else.

.. code-block:: console

   $ cd <WAZUH_INDEXER_REPO>/build-scripts/builder
   $ bash builder.sh -d deb -a x64 -R 0 -p v|WAZUH_CURRENT_TAG| -r v|WAZUH_CURRENT_TAG| -s v|WAZUH_CURRENT_TAG| -n v|WAZUH_CURRENT_TAG| -t v|WAZUH_CURRENT_TAG| -c v|WAZUH_CURRENT_TAG| -u v|WAZUH_CURRENT_TAG| -e <WORK_DIR>/wazuh-engine-|WAZUH_CURRENT|-linux-amd64.tar.gz

+--------+------------------------------------------+-----------+
| Option | Description                              | Default   |
+========+==========================================+===========+
| ``-p`` | wazuh-indexer-plugins branch             | ``main``  |
+--------+------------------------------------------+-----------+
| ``-r`` | wazuh-indexer-reporting branch           | ``main``  |
+--------+------------------------------------------+-----------+
| ``-s`` | wazuh-indexer-security-analytics branch  | ``main``  |
+--------+------------------------------------------+-----------+
| ``-n`` | wazuh-indexer-notifications branch       | ``main``  |
+--------+------------------------------------------+-----------+
| ``-t`` | wazuh-indexer-alerting branch            | ``main``  |
+--------+------------------------------------------+-----------+
| ``-c`` | wazuh-indexer-common-utils branch        | ``main``  |
+--------+------------------------------------------+-----------+
| ``-u`` | wazuh-indexer-security branch            | main      |
+--------+------------------------------------------+-----------+
| ``-e`` | Path of the engine tarball on the host.  | None      |
|        | Required for the ``all`` and ``package`` |           |
|        | stages.                                  |           |
+--------+------------------------------------------+-----------+
| ``-R`` | Package revision                         | ``0``     |
+--------+------------------------------------------+-----------+
| ``-S`` | ``true`` for the release name            | ``false`` |
+--------+------------------------------------------+-----------+
| ``-d`` | ``deb``, ``rpm``, or ``tar``             | ``rpm``   |
+--------+------------------------------------------+-----------+
| ``-a`` | ``x64`` or ``arm64``                     | ``x64``   |
+--------+------------------------------------------+-----------+
| ``-b`` | Stage to run: ``all``, ``build``, or     | ``all``   |
|        | ``package``                              |           |
+--------+------------------------------------------+-----------+
| ``-D`` | Destroy the Docker environment           | None      |
+--------+------------------------------------------+-----------+

The seven plugin branches default to ``main``, even on the ``v|WAZUH_CURRENT_TAG|`` tag of wazuh-indexer. Pass the release tag that matches your build, such as ``v|WAZUH_CURRENT_TAG|``. Release branches such as ``5.0.0`` are removed after the release.

The package lands in ``<WAZUH_INDEXER_REPO>/artifacts/dist``.

Build stages
------------

The builder runs two stages. ``-b all`` runs both in order, and checks for the engine tarball before compiling.

#. ``build`` clones the seven plugin repositories and builds the plugins in order: common-utils, alerting, security-analytics, notifications, reporting, wazuh-indexer-plugins, and wazuh-indexer-security. It records each repository commit in ``artifacts/commits.txt``, then builds the OpenSearch core and leaves it in ``artifacts/core/``. It needs no engine tarball.
#. ``package`` checks the stage contract, sets up the engine tarball, and downloads the CTI snapshots. It then names the minimal package with ``baptizer.sh -m``, copies the core into ``artifacts/dist/`` under that name, and runs ``assemble.sh``.

To run the stages apart, give both the same ``-d``, ``-a``, and ``-R``:

.. code-block:: console
   :emphasize-lines: 1, 3

   $ cd <WAZUH_INDEXER_REPO>/build-scripts/builder
   $ bash builder.sh -b build -d deb -a x64 -R 0 -p v|WAZUH_CURRENT_TAG| -r v|WAZUH_CURRENT_TAG| -s v|WAZUH_CURRENT_TAG| -n v|WAZUH_CURRENT_TAG| -t v|WAZUH_CURRENT_TAG| -c v|WAZUH_CURRENT_TAG| -u v|WAZUH_CURRENT_TAG|
   $ bash builder.sh -b package -d deb -a x64 -R 0 -e <WORK_DIR>/wazuh-engine-|WAZUH_CURRENT|-linux-amd64.tar.gz

The ``package`` stage fails when the checked-out wazuh-indexer commit differs from the one in ``artifacts/commits.txt``.

+--------------------------------+----------------------------------------------------------------+
| Directory under ``artifacts/`` | Contents                                                       |
+================================+================================================================+
| ``dist/``                      | The minimal package, the final package, and its ``.sha512``    |
|                                | checksum                                                       |
+--------------------------------+----------------------------------------------------------------+
| ``core/``                      | The core distribution, handed from the ``build`` stage to the  |
|                                | ``package`` stage                                              |
+--------------------------------+----------------------------------------------------------------+
| ``commits.txt``                | The commit of each repository, recorded by the ``build`` stage |
+--------------------------------+----------------------------------------------------------------+
| ``plugins/``                   | The Wazuh plugin ZIP files                                     |
+--------------------------------+----------------------------------------------------------------+
| ``engine/``                    | The engine tarball                                             |
+--------------------------------+----------------------------------------------------------------+
| ``snapshots/``                 | The CTI snapshots and their ``manifest.json``                  |
+--------------------------------+----------------------------------------------------------------+
| ``maven/``                     | The Maven publications of the OpenSearch fork                  |
+--------------------------------+----------------------------------------------------------------+
| ``tmp/``                       | Scratch space for assembly                                     |
+--------------------------------+----------------------------------------------------------------+

Package naming
--------------

``<WAZUH_INDEXER_REPO>/build-scripts/baptizer.sh`` generates the names. The version comes from ``VERSION.json``.

+----------------------------------------+---------------------------------------------------------------------+
| Convention                             | Name                                                                |
+========================================+=====================================================================+
| Release (``-S true``), DEB and tarball | ``wazuh-indexer_<VERSION>-<REVISION>_<ARCH>.<EXTENSION>``           |
+----------------------------------------+---------------------------------------------------------------------+
| Release (``-S true``), RPM             | ``wazuh-indexer-<VERSION>-<REVISION>.<ARCH>.rpm``                   |
+----------------------------------------+---------------------------------------------------------------------+
| Development (default)                  | ``wazuh-indexer_<VERSION>-<REVISION>_<ARCH>_<COMMITS>.<EXTENSION>`` |
+----------------------------------------+---------------------------------------------------------------------+

In a development name, ``<COMMITS>`` joins seven short hashes with ``-``, in this order: wazuh-indexer, wazuh-indexer-plugins, wazuh-indexer-reporting, wazuh-indexer-security-analytics, wazuh-indexer-notifications, wazuh-indexer-alerting, and wazuh-indexer-security.

+---------+---------------+-----------------+
| Format  | ``x64``       | ``arm64``       |
+=========+===============+=================+
| DEB     | ``amd64``     | ``arm64``       |
+---------+---------------+-----------------+
| RPM     | ``x86_64``    | ``aarch64``     |
+---------+---------------+-----------------+
| Tarball | ``linux-x64`` | ``linux-arm64`` |
+---------+---------------+-----------------+

The package name leaves out the ``stage`` field of ``VERSION.json``, such as ``rc1``. The snapshot download sends the stage as part of the version tag only to a pre-release CTI API, one whose URL contains ``.pre.``. The builder defaults to the production CTI API, which gets the bare version.
