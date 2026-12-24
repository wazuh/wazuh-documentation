.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Build, install, test, and debug the Wazuh manager and agent from sources, with the Makefile targets and flags.

.. _wazuh_makefile:

Building from sources
=====================

Build the Wazuh manager and Wazuh agent as an unprivileged user. Install them as root.

Requirements
------------

The recommended development platform is Ubuntu 24.04. The toolchain needs:

-  GCC 13 or later. The package builders and the C unit-test workflow use GCC 14.3.
-  GNU Make.
-  CMake 3.22.1 or later. The engine refuses an older CMake.
-  ``curl``, ``procps``, and ``git``. The ``deps`` target uses git to download the Wazuh indexer templates that match the checked-out tag. Without git, it takes them from a branch instead.
-  Optional, for the agent only: ``checkmodule`` and ``semodule_package``, which build the agent SELinux policy. The build skips the policy when they are missing.
-  For the C unit tests: CMocka, the zlib and OpenSSL headers, ``lcov``, ``gcov``, and ``genhtml``. The unit-test project refuses to configure without the last three.

On Ubuntu 24.04:

.. code-block:: console

   # apt install gcc g++ make cmake curl procps git
   # apt install checkpolicy semodule-utils
   # apt install libcmocka-dev lcov zlib1g-dev libssl-dev

On Rocky Linux 9, install the packages, then enable the GCC toolset in your build shell:

.. code-block:: console

   # dnf install make cmake gcc-toolset-13-gcc-c++ gcc-toolset-13-gcc procps git
   # dnf install checkpolicy policycoreutils
   # dnf install dnf-plugins-core
   # dnf config-manager --enable crb
   # dnf install libcmocka-devel zlib-devel openssl-devel
   # dnf install epel-release
   # dnf install lcov

.. code-block:: console

   $ scl enable gcc-toolset-13 bash

To build the Windows agent, install the MinGW cross-compiler. Wine and a MinGW build of CMocka are needed only to run the Windows unit tests, as described in ``<WAZUH_REPO>/src/unit_tests/Readme.md``.

.. code-block:: console

   # apt install gcc-mingw-w64-i686 g++-mingw-w64-i686

Compile the source code
-----------------------

Each target first fetches its dependencies with ``deps``, then builds. Run ``deps`` with the same ``TARGET`` you build, because the downloaded set depends on it.

Wazuh manager:

.. code-block:: console

   $ make -C <WAZUH_REPO>/src deps TARGET=manager
   $ make -C <WAZUH_REPO>/src TARGET=manager -j4

Wazuh agent for Linux and macOS:

.. code-block:: console

   $ make -C <WAZUH_REPO>/src deps TARGET=agent
   $ make -C <WAZUH_REPO>/src TARGET=agent -j4

Wazuh agent for Windows:

.. code-block:: console

   $ make -C <WAZUH_REPO>/src deps TARGET=winagent
   $ make -C <WAZUH_REPO>/src TARGET=winagent -j4

``deps`` downloads what the build needs:

-  The external libraries pinned in ``<WAZUH_REPO>/src/deps.lock.mk``, from the pool at packages.wazuh.com/deps/pool/.
-  The ``shared_modules/http-request`` sources, when that submodule directory is empty.
-  The indexer templates and, for the manager, the Wazuh Common Schema flat file.

Precompiled externals are downloaded again on every ``deps`` run. The other downloads stay until ``make -C <WAZUH_REPO>/src clean-deps`` removes them.

``TARGET=server`` is accepted as an alias of ``TARGET=manager``. A goal such as ``make server`` stops with an error, and ``make`` with no ``TARGET`` prints the usage.

Makefile reference
------------------

Available targets
^^^^^^^^^^^^^^^^^

+---------------------+----------------------------------------------------------------+
| Target              | Effect                                                         |
+=====================+================================================================+
| ``deps``            | Fetches the dependencies of ``TARGET``                         |
+---------------------+----------------------------------------------------------------+
| (none) or ``build`` | Builds ``TARGET``. ``install.sh`` runs ``build``.              |
+---------------------+----------------------------------------------------------------+
| ``build-external``  | Builds only the external dependencies                          |
+---------------------+----------------------------------------------------------------+
| ``settings``        | Prints the build settings                                      |
+---------------------+----------------------------------------------------------------+
| ``wpython``         | Installs the embedded Python, the framework, the API, and the  |
|                     | MITRE database under ``INSTALLDIR``                            |
+---------------------+----------------------------------------------------------------+
| ``clean``           | Runs ``clean-test``, ``clean-internals``, ``clean-windows``,   |
|                     | the framework and configuration cleans, and                    |
|                     | ``clean-external``. Keeps the fetched sources.                 |
+---------------------+----------------------------------------------------------------+
| ``clean-deps``      | Removes the fetched external dependencies and the              |
|                     | ``shared_modules/http-request`` contents                       |
+---------------------+----------------------------------------------------------------+
| ``clean-internals`` | Removes the build tree ``src/build``, the unit-test build      |
|                     | trees, and generated headers. Keeps the external dependencies. |
+---------------------+----------------------------------------------------------------+
| ``clean-windows``   | Removes the configuration files that ``TARGET=winagent``       |
|                     | generates in ``src/win32``                                     |
+---------------------+----------------------------------------------------------------+
| ``clean-test``      | Removes coverage data                                          |
+---------------------+----------------------------------------------------------------+

Available flags
^^^^^^^^^^^^^^^

Boolean flags accept ``YES``, ``yes``, ``y``, ``Y``, and ``1``. ``USE_INOTIFY`` also accepts ``auto``. The Makefile ignores any other value, so ``TEST=on`` and ``DEBUG=true`` have no effect.

+-------------------------+----------------------------------------------------------------+
| Flag                    | Effect                                                         |
+=========================+================================================================+
| ``TARGET``              | ``manager``, ``agent``, or ``winagent``                        |
+-------------------------+----------------------------------------------------------------+
| ``DEBUG``               | ``Debug`` build type, without optimization. The default is     |
|                         | ``RelWithDebInfo``.                                            |
+-------------------------+----------------------------------------------------------------+
| ``TEST``                | Unit-test build: test libraries and targets, and no daemon     |
|                         | executables                                                    |
+-------------------------+----------------------------------------------------------------+
| ``ENGINE_TEST``         | Builds the engine tests and benchmarks. Ignored, with a        |
|                         | warning, when ``TEST`` is set.                                 |
+-------------------------+----------------------------------------------------------------+
| ``FSANITIZE``           | AddressSanitizer, LeakSanitizer, and UBSan on the C++ code.    |
|                         | Needs ``DEBUG``.                                               |
+-------------------------+----------------------------------------------------------------+
| ``TSANITIZE``           | ThreadSanitizer on the C++ code. Needs ``DEBUG``. Mutually     |
|                         | exclusive with ``FSANITIZE``.                                  |
+-------------------------+----------------------------------------------------------------+
| ``EXTERNAL_SANITIZE``   | Sanitizers on the external dependencies                        |
+-------------------------+----------------------------------------------------------------+
| ``DISABLE_JEMALLOC``    | Links the daemons without jemalloc. The library is still       |
|                         | fetched and built.                                             |
+-------------------------+----------------------------------------------------------------+
| ``USE_INOTIFY``         | Enables inotify. Every Linux build already has it.             |
+-------------------------+----------------------------------------------------------------+
| ``USE_AUDIT``           | Enables the Linux audit code. The Linux agent enables it by    |
|                         | itself.                                                        |
+-------------------------+----------------------------------------------------------------+
| ``USE_BIG_ENDIAN``      | Builds for a big-endian host                                   |
+-------------------------+----------------------------------------------------------------+
| ``USE_SELINUX``         | Builds the agent SELinux policy. On by default when the        |
|                         | SELinux tools are installed, off for the manager.              |
+-------------------------+----------------------------------------------------------------+
| ``IMAGE_TRUST_CHECKS``  | Windows agent module signature verification: ``0`` disabled,   |
|                         | ``1`` warn (default), ``2`` enforce                            |
+-------------------------+----------------------------------------------------------------+
| ``CA_NAME``             | Root CA required by the module signature verification.         |
|                         | Default: Microsoft Identity Verification Root Certificate      |
|                         | Authority 2020.                                                |
+-------------------------+----------------------------------------------------------------+
| ``HTTP_REQUEST_BRANCH`` | Ref of ``wazuh-http-request`` that ``deps`` downloads when the |
|                         | submodule is not checked out                                   |
+-------------------------+----------------------------------------------------------------+
| ``INSTALLDIR``          | Where the ``wpython`` goal installs the embedded Python.       |
|                         | ``install.sh`` takes its installation directory from           |
|                         | ``USER_DIR``.                                                  |
+-------------------------+----------------------------------------------------------------+
| ``EXTERNAL_SRC_ONLY``   | With ``deps``, downloads only the external sources that        |
|                         | compile as part of the build                                   |
+-------------------------+----------------------------------------------------------------+
| ``DEPS_POOL_URL``       | URL of the dependency pool                                     |
+-------------------------+----------------------------------------------------------------+
| ``V``                   | Prints full compiler messages                                  |
+-------------------------+----------------------------------------------------------------+

A flag stays in the CMake cache, ``<WAZUH_REPO>/src/build/CMakeCache.txt``, once passed. A later plain build still uses it until you reconfigure with the option ``OFF`` or run ``make -C <WAZUH_REPO>/src clean-internals``. Run ``clean-internals`` before switching ``TARGET`` in the same tree.

The Makefile passes these CMake options again on every run, whatever the cache holds:

-  ``TARGET``, ``CA_NAME``, and ``IMAGE_TRUST_CHECKS``.
-  ``INOTIFY_ENABLED`` on Linux, or wherever ``USE_INOTIFY`` is set, except for ``winagent``.
-  ``ENABLE_AUDIT`` for a Linux agent.
-  ``CMAKE_SYMBOLS_IN_RELEASE`` on Linux, on macOS, and for the Windows agent.
-  The MinGW compiler options for ``TARGET=winagent``.

A Linux manager build is hardened with stack protection, ``_FORTIFY_SOURCE=2``, full RELRO, and PIE, except on 32-bit x86. ``DEBUG``, ``TEST``, ``ENGINE_TEST``, ``FSANITIZE``, and ``TSANITIZE`` builds skip the hardening. The configure step prints Compiler hardening: when it applies.

Build output
------------

+-----------------------------------------------+--------------------------------------------------------------+
| Output                                        | Location                                                     |
+===============================================+==============================================================+
| Daemons, CLIs, and Windows ``.exe`` files     | ``<WAZUH_REPO>/src/build/bin/``                              |
+-----------------------------------------------+--------------------------------------------------------------+
| Shared libraries                              | ``<WAZUH_REPO>/src/build/lib/``                              |
+-----------------------------------------------+--------------------------------------------------------------+
| Engine                                        | ``<WAZUH_REPO>/src/build/engine/wazuh-engine``, installed as |
|                                               | ``/var/wazuh-manager/bin/wazuh-manager-analysisd``           |
+-----------------------------------------------+--------------------------------------------------------------+
| Windows agent configuration files for the MSI | ``<WAZUH_REPO>/src/win32/``                                  |
+-----------------------------------------------+--------------------------------------------------------------+

These locations are fixed, and ``install.sh`` installs only from them. A ``TEST=1`` build defines no daemon executables, so a No rule to make target error for a daemon points to a cached ``UNIT_TEST=ON``.

Install and run the Wazuh manager from sources
----------------------------------------------

``install.sh`` builds before it installs, in the same build tree, so the flags cached there end up in the installed binaries. Clear ``TEST`` and the sanitizers first.

.. code-block:: console

   # <WAZUH_REPO>/install.sh

For an unattended installation, set the variables described in ``<WAZUH_REPO>/etc/preloaded-vars.conf``:

.. code-block:: console

   # USER_LANGUAGE="en" USER_INSTALL_TYPE="manager" USER_DIR="/var/wazuh-manager" USER_ENABLE_AUTHD="y" USER_UPDATE="y" USER_AUTO_START="n" <WAZUH_REPO>/install.sh

The manager installs under ``/var/wazuh-manager``, with its configuration in ``/etc/wazuh-manager``. At the end of the run, ``install.sh`` resolves the manager credentials:

-  It seeds the Wazuh manager API passwords.
-  It creates the manager CA in ``/etc/wazuh-manager/ca``.
-  It issues the agent listener and Wazuh manager API certificate pairs into ``/etc/wazuh-manager/certs``.
-  When a Wazuh indexer 5.x runs on the same host, it imports the indexer CA and password.

When the Wazuh indexer runs on another host, supply its trust before you start the manager:

#. Copy the indexer CA, ``/etc/wazuh-indexer/export/ca.pem`` on the indexer node, to ``/etc/wazuh-manager/certs/indexer-ca.pem``, owned by ``root:wazuh-manager`` with mode ``640``.
#. Add ``WAZUH_INDEXER_MANAGER_PASSWORD=<PASSWORD>`` to ``/etc/wazuh-manager/local.env``, owned by ``root:root`` with mode ``600``. ``<PASSWORD>`` is the ``WAZUH_INDEXER_MANAGER_PASSWORD`` value in ``/etc/wazuh-indexer/export/credentials.env`` on the indexer node.
#. Set ``<indexer><hosts><host>`` in ``/etc/wazuh-manager/wazuh-manager.conf`` to ``https://<INDEXER_IP>:9200``.

Start the manager and check its daemons:

.. code-block:: console

   # systemctl daemon-reload
   # systemctl enable --now wazuh-manager
   # /var/wazuh-manager/bin/wazuh-manager-control status

Without the indexer credentials, the start stops before any daemon runs, with Unresolved credentials. Exiting. If other users can read ``local.env``, the start stops with Unsafe credentials. Exiting.

Check the configuration on its own with:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-conf validate

The manager logs go to ``/var/wazuh-manager/logs/``: ``wazuh-manager.log`` for the C and C++ daemons, ``api.log`` for the Wazuh manager API, and ``cluster.log`` for the cluster daemon.

.. _development_agent_from_sources:

Install and run the Wazuh agent from sources
--------------------------------------------

Install the agent as root, with the address of the Wazuh manager:

.. code-block:: console

   # USER_LANGUAGE="en" USER_INSTALL_TYPE="agent" USER_DIR="/var/ossec" USER_AGENT_MANAGER_IP="<MANAGER_IP>" USER_UPDATE="y" <WAZUH_REPO>/install.sh

The installer writes ``<MANAGER_IP>`` into ``<agent><manager><endpoint>`` of ``/var/ossec/etc/ossec.conf``. Enroll the agent with a token. Mint the token on the master node, where ``<MANAGER_ADDRESS>`` is a name or IP address in the listener certificate, such as the private IP address of the master node. ``wazuh-agent-auth`` writes this address into ``<agent><manager><endpoint>``, in place of ``<MANAGER_IP>``:

.. code-block:: console

   # /var/wazuh-manager/bin/wazuh-manager-authd --create-enrollment-token --address <MANAGER_ADDRESS>

The command prints the token, ``<TOKEN>``. Then, on the agent:

.. code-block:: console
   :emphasize-lines: 1

   # echo '<TOKEN>' | /var/ossec/bin/wazuh-agent-auth
   # /var/ossec/bin/wazuh-control start

To package the Windows agent you built with ``TARGET=winagent``, copy the repository tree to a Windows host with WiX Toolset 3.11. ``wazuh-installer-build-msi.bat`` adds ``C:\Program Files (x86)\WiX Toolset v3.11\bin`` to ``PATH``. The ``wix311.exe`` installer requires the .NET Framework 3.5 Windows feature and hangs without it. Without that feature, extract ``wix311-binaries.zip`` from the same release, https://github.com/wixtoolset/wix3/releases/download/wix3112rtm/wix311-binaries.zip, into that folder instead. Set ``<VERSION>`` and ``<REVISION>`` to the agent version and package revision: ``|WAZUH_CURRENT| 1`` builds ``wazuh-agent-|WAZUH_CURRENT|-1.msi``. In an elevated Command Prompt, from ``src\win32`` in the copied tree, generate and install the MSI, then start the agent:

.. code-block:: doscon
   :emphasize-lines: 1, 2

   > wazuh-installer-build-msi.bat <VERSION> <REVISION>
   > start /wait msiexec.exe /i wazuh-agent-<VERSION>-<REVISION>.msi /q WAZUH_ENROLLMENT_TOKEN="<TOKEN>"
   > NET START WazuhSvc

The build script signs the MSI with ``signtool sign /a`` after generating it. Without ``signtool``, which comes with the Windows SDK, or without a code-signing certificate, the signing step fails, the script still exits with code 0, and the unsigned MSI stays in place. The script ends with ``pause``, so press a key to close it. An agent built without code signing logs No signature found for ``wazuh-agent.exe`` at each start, and keeps running.

Run the tests
-------------

Each lane is also a CI workflow under ``<WAZUH_REPO>/.github/workflows/``: ``5_testunit_*``, ``5_testcomponent_*``, and ``5_testintegration_*``.

C unit tests with CMocka, for the manager or the Linux agent. The CMake ``TARGET`` must match the build:

.. code-block:: console
   :emphasize-lines: 1, 2, 3, 4

   $ make -C <WAZUH_REPO>/src deps TARGET=manager
   $ make -C <WAZUH_REPO>/src TARGET=manager TEST=1
   $ mkdir -p <WAZUH_REPO>/src/unit_tests/build
   $ cd <WAZUH_REPO>/src/unit_tests/build
   $ cmake -DTARGET=manager ..
   $ make
   $ ctest --output-on-failure

The project links the libraries of a ``TEST=1`` build and aborts with ``libwazuh_test.a not found`` without them. ``make coverage`` in the same directory writes an HTML report to ``coverage-report/``. With lcov 2.x, such as the lcov of Ubuntu 24.04, ``geninfo`` can stop with ``Unexpected negative count`` and no report is written. Point ``LCOV_PATH`` at a wrapper script that runs ``lcov`` with ``--ignore-errors negative``, for example ``cmake -DTARGET=manager -DLCOV_PATH=<LCOV_WRAPPER> ..``, then run ``make coverage`` again.

C++ module tests with GoogleTest. Each ``5_testunit_<MODULE>.yml`` workflow names the target and the ``ctest`` label:

.. code-block:: console

   $ make -C <WAZUH_REPO>/src deps TARGET=manager
   $ make -C <WAZUH_REPO>/src build-external TARGET=manager TEST=1
   $ cmake -S <WAZUH_REPO>/src -B <WAZUH_REPO>/src/build -DTARGET=manager -DUNIT_TEST=ON
   $ cmake --build <WAZUH_REPO>/src/build --target <MODULE>_utest
   $ cd <WAZUH_REPO>/src/build
   $ ctest --output-on-failure --no-tests=error -L <LABEL>

Engine tests. Do not combine ``ENGINE_TEST`` with ``TEST``:

.. code-block:: console
   :emphasize-lines: 1, 2, 3

   $ make -C <WAZUH_REPO>/src deps TARGET=manager
   $ make -C <WAZUH_REPO>/src TARGET=manager ENGINE_TEST=1
   $ cd <WAZUH_REPO>/src/build/engine
   $ ctest --output-on-failure

Framework and API tests run on Python 3.12 and need the ``wazuh-manager-conf`` binary:

.. code-block:: console
   :emphasize-lines: 1, 2, 3, 4, 10

   $ make -C <WAZUH_REPO>/src deps TARGET=manager
   $ cmake -S <WAZUH_REPO>/src -B <WAZUH_REPO>/src/build -DTARGET=manager
   $ cmake --build <WAZUH_REPO>/src/build --target wazuh-manager-conf
   $ cd <WAZUH_REPO>
   # apt install python3-venv
   $ python3 -m venv venv
   $ source venv/bin/activate
   $ python -m pip install --upgrade pip wheel setuptools
   $ pip install -r framework/requirements-dev.txt --no-build-isolation
   $ export PYTHONPATH=<WAZUH_REPO>/api:<WAZUH_REPO>/framework
   $ python -m pytest framework --ignore=tests
   $ python -m pytest api/api --ignore=test

The integration suites under ``<WAZUH_REPO>/tests/integration/`` run against an installed manager with the QA integration framework. ``<WAZUH_REPO>/.github/test_modules_manager.json`` lists the suites and their tiers.

External dependencies
---------------------

The external libraries, such as curl, OpenSSL, and RocksDB, are built once per platform and published to the pool at packages.wazuh.com/deps/pool/. ``make deps`` downloads the pool entries that ``<WAZUH_REPO>/src/deps.lock.mk`` pins.

To bump a dependency, edit its entry in ``<WAZUH_REPO>/packages/externals/dependencies.json`` and regenerate the lock:

.. code-block:: console

   $ python3 <WAZUH_REPO>/packages/externals/deps.py check
   $ python3 <WAZUH_REPO>/packages/externals/deps.py lock

The ``5_builderpackage_externals.yml`` workflow builds and publishes the missing pool entries after approval. The full procedure is in ``<WAZUH_REPO>/docs/dev/build-external-dependencies.md``.

.. _development_debugging:

Debugging
---------

Debug the installed binaries with GDB. Build with ``DEBUG=1`` for reliable step-by-step debugging, then copy the rebuilt files into the installation as root:

.. code-block:: console

   # cp <WAZUH_REPO>/src/build/engine/wazuh-engine /var/wazuh-manager/bin/wazuh-manager-analysisd
   # cp -a <WAZUH_REPO>/src/build/lib/. /var/wazuh-manager/lib/

Copy the shared libraries together with the daemon. A module library from an older build is loaded by the new daemon at run time and can crash it. The daemons accept ``-f`` to run in the foreground under the debugger.

For release packages, the debug symbols ship separately: ``wazuh-manager-debuginfo`` for RPM and ``wazuh-manager-dbg`` for DEB.
