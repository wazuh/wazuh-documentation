.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Configure core dump generation for Wazuh daemons on Linux and for the Wazuh agent on Windows.

Core dump generation
====================

A core dump saves the memory of a process when it crashes, so you can inspect the crash with GDB. Wazuh doesn't turn core dumps on:

-  The ``wazuh-manager`` and ``wazuh-agent`` systemd units set no ``LimitCORE``, so the Wazuh daemons start with the systemd default soft limit of ``0``.
-  The Wazuh manager daemons run as the ``wazuh-manager`` user, and ``wazuh-agentd`` runs as the ``wazuh`` user. The kernel dumps a process that changed its user only when ``fs.suid_dumpable`` is ``2``.

No Wazuh option or internal option controls core dumps. Configure them on the host with one of the methods below.

Linux with systemd-coredump
---------------------------

systemd-coredump receives each core dump through a pipe, so it stores the dumps of the Wazuh daemons without any change to the Wazuh systemd units. Its ``/usr/lib/sysctl.d/50-coredump.conf`` file also sets ``fs.suid_dumpable`` to ``2``.

#. Install systemd-coredump. On Ubuntu, it replaces the apport core dump handler.

   .. code-block:: console

      # apt install systemd-coredump

#. Check that the kernel sends core dumps to systemd-coredump. The output starts with ``|/usr/lib/systemd/systemd-coredump``.

   .. code-block:: console

      # cat /proc/sys/kernel/core_pattern

#. After a crash, list the stored dumps:

   .. code-block:: console

      # coredumpctl list

#. Show the details of a dump, or open it in GDB. ``coredumpctl debug`` needs the ``gdb`` package. Without the debug symbols package that matches the build, described in :ref:`Debugging <development_debugging>`, the Wazuh frames show as ``??``.

   .. code-block:: console

      # coredumpctl info /var/wazuh-manager/bin/wazuh-manager-remoted
      # coredumpctl debug /var/wazuh-manager/bin/wazuh-manager-remoted

systemd-coredump stores the dumps compressed in ``/var/lib/systemd/coredump/``. Its storage settings and size limits are in ``/etc/systemd/coredump.conf``.

Linux with a core file pattern
------------------------------

Without systemd-coredump, the kernel can write each core dump to a file. The kernel then applies the core size limit of the crashed process, so the Wazuh systemd unit needs a higher ``LimitCORE``.

#. Create the directory for the core files:

   .. code-block:: console

      # mkdir -p /var/lib/coredumps

#. Create ``/etc/sysctl.d/60-wazuh-coredump.conf`` with this content:

   .. code-block:: ini

      kernel.core_pattern = /var/lib/coredumps/core-%e-pid%p-time%t
      fs.suid_dumpable = 2

#. Apply the kernel settings:

   .. code-block:: console

      # sysctl --system

#. Raise the core size limit of the Wazuh manager service, then restart it. For the Wazuh agent, replace ``wazuh-manager`` with ``wazuh-agent``.

   .. code-block:: console

      # mkdir -p /etc/systemd/system/wazuh-manager.service.d
      # printf '[Service]\nLimitCORE=infinity\n' > /etc/systemd/system/wazuh-manager.service.d/coredump.conf
      # systemctl daemon-reload
      # systemctl restart wazuh-manager

The kernel truncates the process name in ``%e`` to 15 characters, so a crash of ``wazuh-manager-remoted`` writes ``core-wazuh-manager-r-pid<PID>-time<EPOCH>``. The files are owned by root with mode ``0600`` and aren't compressed: a core of ``wazuh-manager-remoted`` can take hundreds of megabytes.

To stop the core dumps, delete ``/etc/sysctl.d/60-wazuh-coredump.conf`` and the ``coredump.conf`` drop-in, run ``systemctl daemon-reload``, and restart the service. The kernel settings return to the distribution defaults at the next boot.

Windows agent
-------------

The Wazuh agent MSI configures Windows Error Reporting (WER) to save a full dump when ``wazuh-agent.exe`` crashes. The **Enable debug information generation** checkbox of the installation wizard controls it, and it's selected by default. The installer then creates the ``HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps\wazuh-agent.exe`` key with these values:

+----------------+-------------------+------------------------------------+
| Value          | Type              | Data                               |
+================+===================+====================================+
| ``DumpFolder`` | ``REG_EXPAND_SZ`` | ``%LOCALAPPDATA%\WazuhCrashDumps`` |
+----------------+-------------------+------------------------------------+
| ``DumpType``   | ``REG_DWORD``     | ``2``, a full dump                 |
+----------------+-------------------+------------------------------------+

The ``WazuhSvc`` service runs as LocalSystem, and ``wazuh-agent.exe`` is a 32-bit process, so WER writes the dumps under the 32-bit LocalSystem profile, in ``C:\Windows\SysWOW64\config\systemprofile\AppData\Local\WazuhCrashDumps``. Each dump is named ``wazuh-agent.exe.<PID>.dmp``. The service has no recovery actions, so the agent stays stopped after a crash until you restart it.

For an unattended installation, add ``GENERATE_DUMP=0`` to the ``msiexec`` command to skip the registry key. Uninstalling the agent leaves the key in place, and re-creates it if you deleted it. To stop the dumps on an installed agent, delete the key and restart the agent in an elevated PowerShell:

.. code-block:: ps1con

   > Remove-Item -Path 'HKLM:\SOFTWARE\Microsoft\Windows\Windows Error Reporting\LocalDumps\wazuh-agent.exe'
   > Restart-Service -Name WazuhSvc
