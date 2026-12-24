.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Build Wazuh agent packages for Linux, Windows, and macOS, and wrap them into WPK packages.

Wazuh agent
===========

Linux
-----

Build the Linux agent with the same script as the manager, using ``-t agent``:

.. code-block:: console

   $ <WAZUH_REPO>/packages/generate_package.sh -t agent -a amd64 --system rpm -s <WORK_DIR> -c
   $ <WAZUH_REPO>/packages/generate_package.sh -t agent -a arm64 --system deb -s <WORK_DIR> -d

The agent installs to ``/var/ossec`` by default.

Windows
-------

``generate_compiled_windows_agent.sh`` compiles the Windows agent in a container and packs the tree into a zip. Run it from its own directory.

.. code-block:: console

   $ cd <WAZUH_REPO>/packages/windows
   $ bash generate_compiled_windows_agent.sh -o wazuh-agent-windows.zip -s <WORK_DIR>

+------------------------------------+----------------------------------------------+--------------------------------------+
| Option                             | Description                                  | Default                              |
+====================================+==============================================+======================================+
| ``-o``, ``--output``               | Name of the output zip                       | Required                             |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``-b``, ``--branch``               | Branch to compile                            | The local tree                       |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``--sources``                      | Path of the source tree                      | ``<WAZUH_REPO>``                     |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``-j``, ``--jobs``                 | Parallel jobs                                | ``4``                                |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``-s``, ``--store``                | Destination of the zip                       | The current directory                |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``-d``, ``--debug``                | Build with debug symbols                     | Off                                  |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``-t``, ``--trust_verification``   | Module signature verification: ``0``, ``1``, | ``1``                                |
|                                    | or ``2``                                     |                                      |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``-c``, ``--ca_name``              | Root CA the verification requires            | Microsoft Identity Verification Root |
|                                    |                                              | Certificate Authority 2020           |
+------------------------------------+----------------------------------------------+--------------------------------------+
| ``--dont-build-docker``, ``--tag`` | Reuse a local builder image, and its tag     | Off, ``latest``                      |
+------------------------------------+----------------------------------------------+--------------------------------------+

With module signature verification on, ``wazuh-agent.exe``, ``win32ui.exe``, ``manage_agents.exe``, and ``active-response\bin\block-ip.exe`` verify the signature of each module they load. Mode ``1`` logs a failed check as a warning, and released packages use it. Mode ``2`` stops the process.

Turn the compiled tree into an MSI on a Windows host with WiX Toolset 3.11. The steps are in :ref:`Install and run the Wazuh agent from sources <development_agent_from_sources>`. The CI uses ``<WAZUH_REPO>/packages/windows/generate_wazuh_msi.ps1`` for the same step.

macOS
-----

``<WAZUH_REPO>/packages/macos/generate_wazuh_packages.sh`` builds the macOS ``.pkg`` on a macOS host. The package installs to ``/Library/Ossec``. The script compiles for the host it runs on, so build ``intel64`` packages on an Intel Mac and ``arm64`` packages on an Apple silicon Mac.

The host needs the Xcode Command Line Tools, git, and Homebrew. Xcode itself isn't needed. The Homebrew installer, which ``-x`` runs, supports only Apple silicon. On an Intel Mac, ``-i`` works only with an existing Homebrew installation, and it builds CMake from source.

Install the build dependencies as a user with sudo rights, not as root. Run the build as root, from a shell opened with ``sudo -i``: it installs the agent in ``/Library/Ossec`` to package it. A root shell opened without sudo, such as ``su -``, stops at the git ownership check on the clone. Before the build, the script removes any agent already installed on the host, so don't build on a Mac whose agent you need.

.. code-block:: console

   $ git clone -b v|WAZUH_CURRENT_TAG| https://github.com/wazuh/wazuh.git <WAZUH_REPO>
   $ bash <WAZUH_REPO>/packages/macos/generate_wazuh_packages.sh -i
   # bash <WAZUH_REPO>/packages/macos/generate_wazuh_packages.sh -a arm64 -j 8 -r 0 -s <WORK_DIR> -c

The package lands in ``<WORK_DIR>`` as ``wazuh-agent_|WAZUH_CURRENT|-0_arm64_<COMMIT>.pkg``, with a debug symbols zip and the ``.sha512`` files. On an Intel Mac, leave out ``-a arm64``.

.. list-table::
   :header-rows: 1

   * - Option
     - Description
   * - ``-a``, ``--architecture``
     - ``intel64`` (default) or ``arm64``
   * - ``-b``, ``--branch``
     - Branch or tag to clone and build, such as ``v|WAZUH_CURRENT_TAG|``. Without it, the script builds ``<WAZUH_REPO>``
   * - ``-s``, ``--store-path``
     - Absolute destination path. Default: ``<WAZUH_REPO>/packages/macos/output``
   * - ``-j``, ``--jobs``
     - Parallel jobs. Default: ``2``
   * - ``-r``, ``--revision``
     - Package revision. Default: ``1``
   * - ``-d``, ``--debug``
     - Build with debug symbols
   * - ``-c``, ``--checksum``
     - Generate ``.sha512`` files for the package and the debug symbols zip
   * - ``--is_stage``
     - Use the release name
   * - ``-nc``, ``--not-compile``
     - Package a tree you already compiled with ``make -C <WAZUH_REPO>/src deps TARGET=agent`` and ``make -C <WAZUH_REPO>/src TARGET=agent build``. Each build cleans the tree when it ends. On a tree that isn't compiled, the script still exits with code 0 and writes a package without the agent binaries
   * - ``-v``, ``--verbose``
     - Show additional information during the package generation
   * - ``-i``, ``--install-deps``
     - Install the build dependencies, then exit. Run it as a user with sudo rights, not as root. With ``--not-compile``, only the packaging dependencies.
   * - ``-x``, ``--install-xcode``
     - Install Homebrew, which also installs the Xcode Command Line Tools if they're missing, then exit. Apple silicon only. Run it as a non-root user.
   * - ``--keychain``, ``--keychain-password``, ``--application-certificate``, ``--installer-certificate``
     - Signing settings
   * - ``--notarize``, ``--notarize-path``, ``--developer-id``, ``--team-id``, ``--altool-password``
     - Apple notarization settings

WPK packages
------------

A WPK package lets the Wazuh manager upgrade an agent remotely. ``<WAZUH_REPO>/packages/wpk/generate_wpk_package.sh`` wraps an existing agent package into a signed WPK. Run the script from ``<WAZUH_REPO>/packages/wpk``. It copies ``run.sh`` and ``wpkpack.py`` by relative path, so from any other directory it builds no WPK and still exits with code 0.

+----------------------------------------+-----------------------------------------------------------+
| Option                                 | Description                                               |
+========================================+===========================================================+
| ``-t``, ``--target-system``            | ``linux``, ``windows``, or ``macos``. Required.           |
+----------------------------------------+-----------------------------------------------------------+
| ``-b``, ``--branch``                   | Git branch. Required.                                     |
+----------------------------------------+-----------------------------------------------------------+
| ``-d``, ``--destination``              | Destination path. Required.                               |
+----------------------------------------+-----------------------------------------------------------+
| ``-pn``, ``--package-name``            | Path of the package to pack: ``rpm``, ``deb``, ``apk``,   |
|                                        | ``msi``, or ``pkg``. Required.                            |
+----------------------------------------+-----------------------------------------------------------+
| ``-o``, ``--output``                   | Name of the WPK file. Required.                           |
+----------------------------------------+-----------------------------------------------------------+
| ``-k``, ``--key-dir``                  | Directory of the WPK signing key and certificate, named   |
|                                        | ``wpkcert.key`` and ``wpkcert.pem``                       |
+----------------------------------------+-----------------------------------------------------------+
| ``--aws-wpk-key``, ``--aws-wpk-cert``, | AWS Secrets Manager names of the key and certificate, and |
| ``--aws-wpk-key-region``               | their region                                              |
+----------------------------------------+-----------------------------------------------------------+
| ``-c``, ``--checksum``                 | Generate a checksum                                       |
+----------------------------------------+-----------------------------------------------------------+
| ``--dont-build-docker``, ``--tag``     | Reuse a local builder image, and its tag                  |
+----------------------------------------+-----------------------------------------------------------+

Pass either ``-k`` or the two AWS options to sign the WPK.
