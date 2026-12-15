.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
    :description: Review the platform support, permissions, custom script, and remote command execution requirements for Wazuh command monitoring.

Requirements
============

Before you configure command monitoring, verify that your environment meets the requirements below.

Supported platforms
--------------------

Command monitoring works on Linux, Windows, and macOS endpoints with no extra packages. The Command module runs each command directly, without a shell. Pipes, redirections, and variables reach the command as literal arguments, so call a shell or a script to use them.

Permissions
-----------

Monitored commands run with the privileges of the Wazuh agent. The Command module runs as the ``root`` user and the ``wazuh`` group on Linux and macOS endpoints, and as the Local System account on Windows endpoints.

You need root or administrator privileges to complete the configuration tasks:

-  Editing the :ref:`configuration files <command_monitoring_configuration_files>`
-  Placing custom scripts in protected directories
-  Restarting the Wazuh agent and the Wazuh manager

Custom scripts
--------------

A monitored command can point to a custom script. Every script must meet these conditions:

-  The script exists at the configured path on each monitored endpoint.
-  The script is executable and declares a valid interpreter.


.. _command_monitoring_requirements_remote_command_execution:

Remote command execution
-------------------------

To run commands from a :ref:`centralized configuration <command_monitoring_centralized_configuration>` file, enable remote command execution on every target endpoint. It is disabled by default. To enable it, add :ref:`wazuh_command.remote_commands <internal_options_wazuh_command>`\ ``=1`` to the ``local_internal_options.conf`` file of the Wazuh agent, and restart the Wazuh agent. The :doc:`Configuration <configuration>` section lists the location of this file on each operating system.
