.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The Wazuh manager stores operational logs that are rotated and retained for 31 days by default. Learn more in this section of the documentation.

Logging
=======

The Wazuh manager generates and stores operational logs in the ``/var/wazuh-manager/logs/`` directory.

The table below describes the log files and their storage location on the Wazuh manager.

+------------------------------------------------+----------------------------------------------------------------------------------------------------+
| **Log storage file**                           | **Description**                                                                                    |
+================================================+====================================================================================================+
| ``/var/wazuh-manager/logs/wazuh-manager.log``  | Stores all Wazuh manager logs in plaintext.                                                        |
+------------------------------------------------+----------------------------------------------------------------------------------------------------+
| ``/var/wazuh-manager/logs/wazuh-manager.json`` | Stores all Wazuh manager logs in JSON when ``<log_format>``                                        |
|                                                | includes ``json``. With the default ``plain`` value, the                                           |
|                                                | file stays empty.                                                                                  |
+------------------------------------------------+----------------------------------------------------------------------------------------------------+
| ``/var/wazuh-manager/logs/api.log``            | Stores the Wazuh manager API logs in plaintext.                                                    |
+------------------------------------------------+----------------------------------------------------------------------------------------------------+
| ``/var/wazuh-manager/logs/api.json``           | Stores the Wazuh manager API logs in JSON when the                                                 |
|                                                | ``logs.format`` option in                                                                          |
|                                                | :ref:`/var/wazuh-manager/api/configuration/api.yaml <api_configuration_api_configuration_options>` |
|                                                | includes ``json``. With the default ``plain`` value, the                                           |
|                                                | file isn't created.                                                                                |
+------------------------------------------------+----------------------------------------------------------------------------------------------------+
| ``/var/wazuh-manager/logs/cluster.log``        | Stores all Wazuh cluster logs in plaintext.                                                        |
+------------------------------------------------+----------------------------------------------------------------------------------------------------+

Configuration
-------------

The following :doc:`<logging> block </user-manual/reference/wazuh-manager-conf/logging>` represents the default logging configuration in the Wazuh manager ``/etc/wazuh-manager/wazuh-manager.conf`` file:

.. code-block:: xml
   :emphasize-lines: 3-5

   <wazuh_config>
     ...
     <logging>
       <log_format>plain</log_format>
     </logging>
     ...
   </wazuh_config>

Where:

-  The ``<log_format>`` specifies the format of internal logs (JSON or plaintext). The default value is ``plain`` for plaintext logs. The allowed values are ``plain``, ``json``, and ``plain,json``.
-  The ``<logging>`` block configures logs written by Wazuh manager daemons and the Wazuh normalization engine, including ``wazuh-manager.log`` and ``wazuh-manager.json``. It does not affect Wazuh manager API logs.

Log compression and rotation
----------------------------

The following table shows how the Wazuh manager rotates and keeps each log file.

+--------------------------------------------------+--------------------------------------------------------------+-------------------------------------------------------------------------+----------------------------------------------+--------------------------------------------------------------------+
| **File**                                         | **Rotation**                                                 | **Rotated files**                                                       | **Retention**                                | **Settings**                                                       |
+==================================================+==============================================================+=========================================================================+==============================================+====================================================================+
| ``wazuh-manager.log`` and ``wazuh-manager.json`` | Daily, shortly after midnight, and whenever the file reaches | ``/var/wazuh-manager/logs/wazuh/<YEAR>/<MONTH>/wazuh-<DAY>.log.gz``     | 31 days by default.                          | The ``wazuh_modules.manager_task_log_*`` internal options.         |
|                                                  | 512 MB.                                                      | and ``wazuh-<DAY>.json.gz``. A second rotation on the same              |                                              |                                                                    |
|                                                  |                                                              | day adds a ``-<NNN>`` counter.                                          |                                              |                                                                    |
+--------------------------------------------------+--------------------------------------------------------------+-------------------------------------------------------------------------+----------------------------------------------+--------------------------------------------------------------------+
| ``api.log``                                      | Daily at midnight, or by file size when ``logs.max_size`` is | ``/var/wazuh-manager/logs/api/<YEAR>/<MONTH>/api.log-<DAY>.gz``         | Kept. The Wazuh manager doesn't delete them. | :ref:`logs.max_size <api_configuration_api_configuration_options>` |
|                                                  | set.                                                         |                                                                         |                                              | in ``/var/wazuh-manager/api/configuration/api.yaml``.              |
|                                                  |                                                              |                                                                         |                                              |                                                                    |
|                                                  |                                                              | With ``logs.max_size`` set: ``api.log-<DAY>_<N>.gz``, where             |                                              |                                                                    |
|                                                  |                                                              | ``<N>`` numbers the rotations of that day.                              |                                              |                                                                    |
+--------------------------------------------------+--------------------------------------------------------------+-------------------------------------------------------------------------+----------------------------------------------+--------------------------------------------------------------------+
| ``cluster.log``                                  | Daily at midnight.                                           | ``/var/wazuh-manager/logs/cluster/<YEAR>/<MONTH>/cluster.log-<DAY>.gz`` | Kept. The Wazuh manager doesn't delete them. | None.                                                              |
+--------------------------------------------------+--------------------------------------------------------------+-------------------------------------------------------------------------+----------------------------------------------+--------------------------------------------------------------------+

Where:

-  The ``<YEAR>`` indicates the year of the logged entries.
-  The ``<MONTH>`` indicates the month of the logged entries, as a three-letter abbreviation such as ``Jun``.
-  The ``<DAY>`` indicates the day of the logged entries.

For example, the log file ``/var/wazuh-manager/logs/cluster.log`` for ``June 1, 2026`` is compressed after midnight and stored in the ``/var/wazuh-manager/logs/cluster/2026/Jun/`` directory. You can list the contents of the directory by executing the command below:

.. code-block:: console

   # ls -la /var/wazuh-manager/logs/cluster/2026/Jun/

The command output looks similar to this:

.. code-block:: none
   :class: output
   :emphasize-lines: 4

   total 24
   drwxr-x--- 2 wazuh-manager wazuh-manager  4096 Jun  2 09:13 .
   drwxr-x--- 3 wazuh-manager wazuh-manager  4096 Jun  2 09:13 ..
   -rw-r----- 1 wazuh-manager wazuh-manager 12728 Jun  2 09:13 cluster.log-01.gz

The Wazuh manager appends the suffix ``-<DAY>`` to the original filename as the output shows (``cluster.log-01.gz``).

The ``wazuh_modules.manager_task_log_*`` :ref:`internal options <internal_options_manager_wazuh_modules>` in the ``/etc/wazuh-manager/wazuh-manager-internal-options.conf`` file control the rotation schedule, size threshold, compression, daily rotation slots, and retention period of the ``wazuh-manager.log`` and ``wazuh-manager.json`` files. The Wazuh manager reads these options when it starts, so restart the Wazuh manager after you change them. For example, add ``wazuh_modules.manager_task_log_keep_days=7`` to keep rotated files for 7 days.

The following table lists the options, their default values, and their allowed values.

+----------------------------------------------------+-------------+--------------------+------------------------------------------------------------+
| **Option**                                         | **Default** | **Allowed values** | **Description**                                            |
+====================================================+=============+====================+============================================================+
| ``wazuh_modules.manager_task_log_rotate``          | 1           | 0 - 1              | Turns log rotation on (1) or off (0). 0 turns off both the |
|                                                    |             |                    | daily and the size-based rotation.                         |
+----------------------------------------------------+-------------+--------------------+------------------------------------------------------------+
| ``wazuh_modules.manager_task_log_size_rotate``     | 512         | 0 - 4096           | Size, in MB, at which a log file is rotated. 0 turns off   |
|                                                    |             |                    | size-based rotation and keeps the daily rotation.          |
+----------------------------------------------------+-------------+--------------------+------------------------------------------------------------+
| ``wazuh_modules.manager_task_log_compress``        | 1           | 0 - 1              | Compresses rotated files with gzip (1) or keeps them       |
|                                                    |             |                    | uncompressed (0).                                          |
+----------------------------------------------------+-------------+--------------------+------------------------------------------------------------+
| ``wazuh_modules.manager_task_log_daily_rotations`` | 12          | 1 - 256            | Maximum number of rotated files per day for each log file. |
+----------------------------------------------------+-------------+--------------------+------------------------------------------------------------+
| ``wazuh_modules.manager_task_log_day_wait``        | 10          | 1 - 600            | Seconds after local midnight at which the daily rotation   |
|                                                    |             |                    | runs.                                                      |
+----------------------------------------------------+-------------+--------------------+------------------------------------------------------------+
| ``wazuh_modules.manager_task_log_keep_days``       | 31          | 0 - 500            | Number of days to keep rotated files. 0 keeps none.        |
+----------------------------------------------------+-------------+--------------------+------------------------------------------------------------+

Rotated ``api.log`` and ``cluster.log`` files stay on disk until you remove them. Remove or archive them on a schedule, for example to a log management system or a backup server.
