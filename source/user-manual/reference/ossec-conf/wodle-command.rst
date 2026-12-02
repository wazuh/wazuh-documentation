.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the wodle name="command" configuration section of ossec.conf, which configures scheduled command execution and output collection.

.. _reference_ossec_wodle_command:

wodle name="command"
=======================

.. topic:: XML section name

   .. code-block:: xml

      <wodle name="command">
      </wodle>

Configures the command module, which runs a command or script on the Wazuh agent on a schedule. The module sends the command output to the Wazuh manager for analysis.

Options
-------

Main options

- `disabled`_
- `tag`_
- `command`_
- `ignore_output`_
- `timeout`_
- `verify_md5`_
- `verify_sha1`_
- `verify_sha256`_
- `skip_verification`_

Scheduling options

- `run_on_start`_
- `interval`_
- `day`_
- `wday`_
- `time`_

disabled
^^^^^^^^

Disable the Command module.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

tag
^^^

Descriptive name for the command.

+----------------------+------------------+
| **Default value**    | N/A              |
+----------------------+------------------+
| **Allowed values**   | Characters set   |
+----------------------+------------------+

command
^^^^^^^

Path and arguments of the command to be executed. A script that runs directly must be executable, for example after ``chmod +x /root/script.sh``. The Wazuh agent runs the command directly, without a shell. It splits the line into arguments at spaces, and only double quotes group words into one argument. Single quotes, pipes, redirections, and ``$VARIABLES`` reach the program as literal arguments. To use them, put them in a script, or call a shell, as in ``/bin/sh -c "<COMMAND>"``.

+----------------------+--------------------------------------------------------------------------------------+
| **Default value**    | N/A                                                                                  |
+----------------------+--------------------------------------------------------------------------------------+
| **Allowed values**   | An existing command; path to a binary; path to a script                              |
+----------------------+--------------------------------------------------------------------------------------+

.. note::
   On Windows, PowerShell doesn't run ``.ps1`` scripts if the execution policy blocks them, and the command fails with ``running scripts is disabled on this system``. Call PowerShell with the ``-ExecutionPolicy Bypass`` option, for example ``<command>powershell.exe -ExecutionPolicy Bypass -File C:\tmp\test.ps1</command>``, or change the execution policy of the endpoint.

ignore_output
^^^^^^^^^^^^^^

Ignore the command output when executed.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

timeout
^^^^^^^

Maximum time, in seconds, that the module waits for the command to finish. With 0, it waits indefinitely. When the timeout expires, the Wazuh agent stops the command. On Linux and macOS, the process group receives ``SIGTERM``, then ``SIGKILL`` after ``wazuh_modules.kill_timeout`` seconds, 10 by default. The agent logs ``Timeout overtaken.``, and the event reports exit code ``-1``.

+----------------------+-------------------------------+
| **Default value**    | 0                             |
+----------------------+-------------------------------+
| **Allowed values**   | A positive number (seconds)   |
+----------------------+-------------------------------+

verify_md5
^^^^^^^^^^^

Verify the MD5 sum of the file the command starts with. For ``<command>/bin/bash /root/script.sh</command>``, that file is ``/bin/bash``, not the script. To verify the script, run it directly, as in the example.

+----------------------+----------------+
| **Default value**    | n/a            |
+----------------------+----------------+
| **Allowed values**   | MD5 checksum   |
+----------------------+----------------+

verify_sha1
^^^^^^^^^^^^

Verify the SHA1 sum of the file the command starts with. For ``<command>/bin/bash /root/script.sh</command>``, that file is ``/bin/bash``, not the script. To verify the script, run it directly, as in the example.

+----------------------+-----------------+
| **Default value**    | n/a             |
+----------------------+-----------------+
| **Allowed values**   | SHA1 checksum   |
+----------------------+-----------------+

verify_sha256
^^^^^^^^^^^^^^

Verify the SHA256 sum of the file the command starts with. For ``<command>/bin/bash /root/script.sh</command>``, that file is ``/bin/bash``, not the script. To verify the script, run it directly, as in the example.

+----------------------+-------------------+
| **Default value**    | n/a               |
+----------------------+-------------------+
| **Allowed values**   | SHA256 checksum   |
+----------------------+-------------------+

skip_verification
^^^^^^^^^^^^^^^^^^^

Run the defined command even when the checksum does not match. In this case, the agent logs that checksum verification failed but still runs the application.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

run_on_start
^^^^^^^^^^^^^

Runs the command as soon as the Wazuh agent starts.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

.. _wodle_command_interval:

interval
^^^^^^^^

Time between commands executions.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | 2s                                                                                           |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character indicating a time unit, such as, s (seconds), m    |
|                      | (minutes), h (hours), d (days), M (months).                                                  |
|                      |                                                                                              |
+----------------------+----------------------------------------------------------------------------------------------+

.. _wodle_command_day:

day
^^^

Day of the month to run the scan.

+----------------------+----------------------------+
| **Default value**    | n/a                        |
+----------------------+----------------------------+
| **Allowed values**   | Day of the month [1..31]   |
+----------------------+----------------------------+

.. note::
   When the ``day`` option is set, the interval value must be a multiple of months. By default, the interval is set to a month.

.. _wodle_command_wday:

wday
^^^^

Day of the week to run the scan. This option is **not compatible** with the day option.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | n/a                                                                                          |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | Day of the week:                                                                             |
|                      | - sunday/sun                                                                                 |
|                      | - monday/mon                                                                                 |
|                      | - tuesday/tue                                                                                |
|                      | - wednesday/wed                                                                              |
|                      | - thursday/thu                                                                               |
|                      | - friday/fri                                                                                 |
|                      | - saturday/sat                                                                               |
+----------------------+----------------------------------------------------------------------------------------------+

.. note::
   When the ``wday`` option is set, the interval value must be a multiple of weeks. By default, the interval is set to a week.

.. _wodle_command_time:

time
^^^^

Time of the day to run the scan. It must be represented in the format *hh:mm*.

+----------------------+-----------------------+
| **Default value**    | n/a                   |
+----------------------+-----------------------+
| **Allowed values**   | Time of day [hh:mm]   |
+----------------------+-----------------------+

.. note::
   When the time option is set, the interval value must be a multiple of days or weeks. By default, the interval is set to a day.

Centralized configuration
-----------------------------

You can define commands in the centralized configuration, ``agent.conf``. Remote commands are disabled by default for security reasons, so the Wazuh agent runs them only after you enable them.

To enable them, add the following line to ``/var/ossec/etc/local_internal_options.conf`` on Linux agents, or ``C:\Program Files (x86)\ossec-agent\local_internal_options.conf`` on Windows agents, and restart the Wazuh agent:

.. code-block:: ini

   wazuh_command.remote_commands=1

Example of configuration
----------------------------

.. code-block:: xml

   <wodle name="command">
     <disabled>no</disabled>
     <tag>test</tag>
     <command>/root/script.sh</command>
     <interval>1d</interval>
     <ignore_output>no</ignore_output>
     <run_on_start>yes</run_on_start>
     <timeout>0</timeout>
     <verify_md5>5aada3704685dad6fd27beb58e6687de</verify_md5>
     <verify_sha1>da39a3ee5e6b4b0d3255bfef95601890afd80709</verify_sha1>
     <verify_sha256>292a188e498caea5c5fbfb0beca413c980e7a5edf40d47cf70e1dbc33e4f395e</verify_sha256>
   </wodle>
