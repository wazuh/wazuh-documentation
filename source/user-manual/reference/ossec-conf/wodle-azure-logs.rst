.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the wodle name="azure-logs" configuration section of ossec.conf, which configures the collection of logs from Azure Log Analytics, Microsoft Graph, and Azure Storage.

.. _reference_ossec_wodle_azure_logs:

wodle name="azure-logs"
==========================

Prerequisite: the Wazuh module for Azure runs on a Wazuh agent and needs Python 3 and the Python packages listed in the :ref:`Prerequisites of Monitoring Microsoft Azure platform and services <azure_platform_and_services_prerequisites>`.

.. topic:: XML section name

   .. code-block:: xml

      <wodle name="azure-logs">
      </wodle>

Configures the Wazuh module for Azure, which collects logs from Azure Log Analytics, Microsoft Graph, and Azure Storage.

Options
-------

- `disabled`_
- `interval`_
- `run_on_start`_
- `day`_
- `wday`_
- `time`_
- `timeout`_
- `log_analytics`_
- `graph`_
- `storage`_

disabled
^^^^^^^^

Disables the Azure-Logs module.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

interval
^^^^^^^^

The interval between Azure-Logs executions.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | 1d                                                                                           |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character indicating a time unit, such as, s (seconds), m    |
|                      | (minutes), h (hours), d (days), w (weeks), M (months)                                        |
+----------------------+----------------------------------------------------------------------------------------------+

The ``day``, ``wday``, and ``time`` options restrict the interval value, as their notes describe. Without them, ``interval`` takes any allowed value.

run_on_start
^^^^^^^^^^^^^

Run evaluation immediately when the service is started.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

day
^^^

Day of the month to run the Azure-Logs.

+----------------------+----------------------------+
| **Default value**    | n/a                        |
+----------------------+----------------------------+
| **Allowed values**   | Day of the month [1..31]   |
+----------------------+----------------------------+

.. note::
   When the ``day`` option is set, the interval value must be a multiple of months. By default, the interval is set to a month.

wday
^^^^

Day of the week to run the Azure-Logs. This option is **not compatible** with the day option.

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

time
^^^^

Time of the day to run the Azure-Logs. It has to be represented in the format *hh:mm*.

+----------------------+-----------------------+
| **Default value**    | n/a                   |
+----------------------+-----------------------+
| **Allowed values**   | Time of day [hh:mm]   |
+----------------------+-----------------------+

.. note::
   When only the ``time`` option is set, the interval value must be a multiple of days or weeks. By default, the interval is set to a day.

timeout
^^^^^^^

Timeout for each evaluation. In case the execution takes longer than the specified timeout, it stops.

+----------------------+----------------------------------------+
| **Default value**    | 3600                                   |
+----------------------+----------------------------------------+
| **Allowed values**   | A positive number of seconds, from 1   |
+----------------------+----------------------------------------+

log_analytics
^^^^^^^^^^^^^^


This block configures the integration with Azure Log Analytics REST API.

- `log_analytics\\application_id`_
- `log_analytics\\application_key`_
- `log_analytics\\auth_path`_
- `log_analytics\\tenantdomain`_
- `log_analytics\\request`_

log_analytics\\application_id
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

ID of the application that authenticates to the Azure Log Analytics API. Use it together with ``application_key``, and not with ``auth_path``.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any string   |
+----------------------+--------------+

log_analytics\\application_key
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Key of the application that authenticates to the Azure Log Analytics API. Use it together with ``application_id``, and not with ``auth_path``.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any string   |
+----------------------+--------------+

log_analytics\\auth_path
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Path of the file that contains the application identifier and the application key for authentication in order to use the Azure Log Analytics API. Incompatible with ``application_id`` and ``application_key`` options.

+----------------------+-------------+
| **Default value**    | N/A         |
+----------------------+-------------+
| **Allowed values**   | File path   |
+----------------------+-------------+

File example:

.. code-block:: ini

   application_id = 8b7...c14
   application_key = w22...91x

log_analytics\\tenantdomain
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Domain of the Microsoft Entra ID tenant, for example ``wazuh.onmicrosoft.com``. It is shown as **Primary domain** on the **Overview** page of Microsoft Entra ID in the Azure portal. The Azure Log Analytics API uses the Microsoft Entra ID authentication scheme.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any String   |
+----------------------+--------------+

log_analytics\\request
~~~~~~~~~~~~~~~~~~~~~~~~~~

Holds the options of one query. You can add more than one request block.

Request options

- `log_analytics\\request\\tag`_
- `log_analytics\\request\\query`_
- `log_analytics\\request\\workspace`_
- `log_analytics\\request\\timeout`_
- `log_analytics\\request\\time_offset`_

log_analytics\\request\\tag
""""""""""""""""""""""""""""""""

Optional tag added to the collected events, so you can search for them.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any String   |
+----------------------+--------------+

log_analytics\\request\\query
""""""""""""""""""""""""""""""""""

This is the query made to the Azure Log Analytics API. This option is compatible with any valid query accepted by the Log Analytics portal, as long as it doesn't contain double quotes (``"``). If you need to use double quotes, you must replace them with single ones (``'``) or escape them by using the backslash character (``\"``).

Here are some examples of valid queries:

.. code-block:: none

   AuditLogs | where OperationVersion contains '1'
   AuditLogs | where OperationVersion contains \"1\"

For more information on Log Analytics query's language, check the `Azure documentation <https://docs.microsoft.com/en-us/azure/azure-monitor/logs/get-started-queries>`__.

+----------------------+------------------------------------+
| **Default value**    | N/A                                |
+----------------------+------------------------------------+
| **Allowed values**   | Any String without double quotes   |
+----------------------+------------------------------------+

log_analytics\\request\\workspace
""""""""""""""""""""""""""""""""""""""

ID of the Log Analytics workspace to query.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any String   |
+----------------------+--------------+

log_analytics\\request\\timeout
""""""""""""""""""""""""""""""""""""

Timeout for each request evaluation. This option overwrites the general `timeout`_ option. In case the execution takes longer than the specified timeout, it stops.

+----------------------+-------------------------------+
| **Default value**    | 0                             |
+----------------------+-------------------------------+
| **Allowed values**   | A positive number (seconds)   |
+----------------------+-------------------------------+

log_analytics\\request\\time_offset
""""""""""""""""""""""""""""""""""""""""

How far back the query looks from the current time. For example, ``1d`` returns the events generated in the last day.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | Date of execution at 00:00:00                                                                |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character indicating a time unit, such as, m (minutes), h    |
|                      | (hours), d (days)                                                                            |
+----------------------+----------------------------------------------------------------------------------------------+

Example of log_analytics configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: xml

   <wodle name="azure-logs">
     <disabled>no</disabled>
     <day>15</day>
     <time>02:00</time>
     <run_on_start>yes</run_on_start>
     <log_analytics>
       <auth_path>/var/ossec/wodles/credentials/log_analytics_credentials</auth_path>
       <tenantdomain>wazuh.onmicrosoft.com</tenantdomain>
       <request>
         <tag>azure-activity</tag>
         <query>AzureActivity | where SubscriptionId == 2d7...61d </query>
         <workspace>d6b...efa</workspace>
         <time_offset>36h</time_offset>
       </request>
     </log_analytics>
   </wodle>

graph
^^^^^

This block configures the integration with the Microsoft Graph API.

- `graph\\application_id`_
- `graph\\application_key`_
- `graph\\auth_path`_
- `graph\\tenantdomain`_
- `graph\\request`_

graph\\application_id
~~~~~~~~~~~~~~~~~~~~~~~~~

ID of the application that authenticates to the Microsoft Graph API. Use it together with ``application_key``, and not with ``auth_path``.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any string   |
+----------------------+--------------+

graph\\application_key
~~~~~~~~~~~~~~~~~~~~~~~~~~

Key of the application that authenticates to the Microsoft Graph API. Use it together with ``application_id``, and not with ``auth_path``.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any string   |
+----------------------+--------------+

graph\\auth_path
~~~~~~~~~~~~~~~~~~~~

Path of the file that contains the application identifier and the application key for authentication in order to use the Microsoft Graph API. Incompatible with the ``application_id`` and ``application_key`` options.

+----------------------+-------------+
| **Default value**    | N/A         |
+----------------------+-------------+
| **Allowed values**   | File path   |
+----------------------+-------------+

graph\\tenantdomain
~~~~~~~~~~~~~~~~~~~~~~~

Domain of the Microsoft Entra ID tenant, for example ``wazuh.onmicrosoft.com``. It is shown as **Primary domain** on the **Overview** page of Microsoft Entra ID in the Azure portal. The Microsoft Graph API uses the Microsoft Entra ID authentication scheme.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any String   |
+----------------------+--------------+

graph\\request
~~~~~~~~~~~~~~~~~~

Holds the options of one query. You can add more than one request block.

Request options

+-------------------------------+----------------------------------------------------------------------------------------------+
| Options                       | Allowed values                                                                               |
+===============================+==============================================================================================+
| graph\\request\\tag           | Any string                                                                                   |
+-------------------------------+----------------------------------------------------------------------------------------------+
| graph\\request\\query         | Any string containing auditLogs/directoryaudits, auditLogs/signIns or auditLogs/provisioning |
|                               | plus any optional query parameter                                                            |
+-------------------------------+----------------------------------------------------------------------------------------------+
| graph\\request\\timeout       | A positive number (seconds)                                                                  |
+-------------------------------+----------------------------------------------------------------------------------------------+
| graph\\request\\time_offset   | A positive number + suffix                                                                   |
+-------------------------------+----------------------------------------------------------------------------------------------+

graph\\request\\tag
""""""""""""""""""""""""

Optional tag added to the collected events, so you can search for them.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any String   |
+----------------------+--------------+

graph\\request\\query
""""""""""""""""""""""""""

The query used to obtain the logs from the Microsoft Graph API. The query value must be ``auditLogs/directoryaudits``, ``auditLogs/signIns``, or ``auditLogs/provisioning`` in conjunction with the desired optional parameters and filters available for these report types. Check this `Microsoft Activity reports <https://docs.microsoft.com/en-us/graph/api/resources/azure-ad-auditlog-overview?view=graph-rest-1.0>`__ reference page to learn more about how the activity reports work and the available query parameters for each one.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | N/A                                                                                          |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | Any string containing auditLogs/directoryaudits, auditLogs/signIns or auditLogs/provisioning |
|                      | plus any optional query parameter                                                            |
+----------------------+----------------------------------------------------------------------------------------------+

graph\\request\\timeout
""""""""""""""""""""""""""""

Timeout for each request evaluation. This option overwrites the general timeout option. In case the execution takes longer than the specified timeout, it stops.

+----------------------+-------------------------------+
| **Default value**    | 0                             |
+----------------------+-------------------------------+
| **Allowed values**   | A positive number (seconds)   |
+----------------------+-------------------------------+

graph\\request\\time_offset
""""""""""""""""""""""""""""""""

How far back the query looks from the current time. For example, ``1d`` returns the events generated in the last day.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | Date of execution at 00:00:00                                                                |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character indicating a time unit, such as, m (minutes), h    |
|                      | (hours), d (days)                                                                            |
+----------------------+----------------------------------------------------------------------------------------------+

Example of graph configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: xml

   <wodle name="azure-logs">
     <disabled>no</disabled>
     <wday>Friday</wday>
     <time>12:00</time>
     <run_on_start>no</run_on_start>
     <timeout>1800</timeout>
     <graph>
       <auth_path>/var/ossec/wodles/credentials/graph_credentials</auth_path>
       <tenantdomain>wazuh.onmicrosoft.com</tenantdomain>
       <request>
         <tag>microsoft-entra_id</tag>
         <query>auditLogs/directoryaudits</query>
         <time_offset>1d</time_offset>
       </request>
     </graph>
   </wodle>

storage
^^^^^^^

This block configures the integration with Azure Storage.

- `storage\\account_name`_
- `storage\\account_key`_
- `storage\\auth_path`_
- `storage\\tag`_
- `storage\\container`_

storage\\account_name
~~~~~~~~~~~~~~~~~~~~~~~~~

Name of the Azure Storage account to authenticate with. Use it together with ``account_key``, and not with ``auth_path``.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any string   |
+----------------------+--------------+

storage\\account_key
~~~~~~~~~~~~~~~~~~~~~~~~

Access key of the Azure Storage account. Use it together with ``account_name``, and not with ``auth_path``.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any string   |
+----------------------+--------------+

storage\\auth_path
~~~~~~~~~~~~~~~~~~~~~~

Path of the file that contains the account name and the account key for authentication. Incompatible with ``account_name`` and ``account_key`` options.

+----------------------+-------------+
| **Default value**    | N/A         |
+----------------------+-------------+
| **Allowed values**   | File path   |
+----------------------+-------------+

storage\\tag
~~~~~~~~~~~~~~~

Optional tag added to the collected events, so you can search for them.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Any String   |
+----------------------+--------------+

storage\\container
~~~~~~~~~~~~~~~~~~~~~~

- `storage\\container name`_
- `storage\\container\\blobs`_
- `storage\\container\\content_type`_
- `storage\\container\\timeout`_
- `storage\\container\\time_offset`_
- `storage\\container\\path`_

storage\\container name
""""""""""""""""""""""""""""

Specifies the name of the container. Enter ``*`` to access all account containers.

+----------------------+------------------+
| **Default value**    | N/A              |
+----------------------+------------------+
| **Allowed values**   | Any String/"*"   |
+----------------------+------------------+

storage\\container\\blobs
""""""""""""""""""""""""""""""

Specifies the extension of the blobs like ``.json``. Enter ``*`` to access all the containers blobs.

.. note::
   Every matching blob must have the format set in ``content_type``, or the module can't read it correctly. Take care when you set blobs to ``*``.

+----------------------+-----------------+
| **Default value**    | *               |
+----------------------+-----------------+
| **Allowed values**   | Extension/"*"   |
+----------------------+-----------------+

storage\\container\\content_type
""""""""""""""""""""""""""""""""""""""

This parameter indicates the format of the blobs' content. The available values are:

- **text**. Plain text. Each line is a log.
- **json_file**. The blob contains records of logs in standard json format.
- **json_inline**. Each line is a log in json format.

The format of logs stored in Azure accounts is **inline JSON**.

+----------------------+------------------------------+
| **Default value**    | json_inline                  |
+----------------------+------------------------------+
| **Allowed values**   | text/json_file/json_inline   |
+----------------------+------------------------------+

storage\\container\\timeout
""""""""""""""""""""""""""""""""

Timeout for each request evaluation. This option overwrites the general `timeout`_ option. In case the execution takes longer than the specified timeout, it stops.

+----------------------+-------------------------------+
| **Default value**    | 0                             |
+----------------------+-------------------------------+
| **Allowed values**   | A positive number (seconds)   |
+----------------------+-------------------------------+

storage\\container\\time_offset
""""""""""""""""""""""""""""""""""""

How far back the query looks from the current time. For example, ``1d`` returns the events generated in the last day.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | Date of execution at 00:00:00                                                                |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character indicating a time unit, such as, m (minutes), h    |
|                      | (hours), d (days)                                                                            |
+----------------------+----------------------------------------------------------------------------------------------+

storage\\container\\path
""""""""""""""""""""""""""""""

Defines, for the container, a path to search for logs. If it isn't present, the module retrieves all the blobs starting from the root level.

+----------------------+--------------+
| **Default value**    | N/A          |
+----------------------+--------------+
| **Allowed values**   | Valid path   |
+----------------------+--------------+

Example of storage configuration
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: xml

   <wodle name="azure-logs">
     <disabled>no</disabled>
     <interval>1d</interval>
     <run_on_start>yes</run_on_start>
     <storage>
       <auth_path>/var/ossec/wodles/credentials/storage_credentials</auth_path>
       <tag>azure-activity</tag>
       <container name="insights-operational-logs">
         <blobs>.json</blobs>
         <content_type>json_inline</content_type>
         <time_offset>24h</time_offset>
         <path>info-logs</path>
       </container>
       <container name="audit-logs"/>
     </storage>
   </wodle>

Example with all integrations
-----------------------------

.. code-block:: xml

   <wodle name="azure-logs">
     <disabled>no</disabled>
     <day>15</day>
     <time>02:00</time>
     <run_on_start>yes</run_on_start>
     <log_analytics>
       <auth_path>/var/ossec/wodles/credentials/log_analytics_credentials</auth_path>
       <tenantdomain>wazuh.onmicrosoft.com</tenantdomain>
       <request>
         <tag>azure-activity</tag>
         <query>AzureActivity | where SubscriptionId == 2d7...61d </query>
         <workspace>d6b...efa</workspace>
         <time_offset>36h</time_offset>
       </request>
     </log_analytics>
     <graph>
       <auth_path>/var/ossec/wodles/credentials/graph_credentials</auth_path>
       <tenantdomain>wazuh.onmicrosoft.com</tenantdomain>
       <request>
         <tag>microsoft-entra_id</tag>
         <query>auditLogs/directoryaudits</query>
         <timeout>7200</timeout>
         <time_offset>1d</time_offset>
       </request>
     </graph>
     <storage>
       <auth_path>/var/ossec/wodles/credentials/storage_credentials</auth_path>
       <tag>azure-activity</tag>
       <container name="insights-operational-logs">
         <blobs>.json</blobs>
         <content_type>json_inline</content_type>
         <time_offset>24h</time_offset>
         <path>info-logs</path>
       </container>
       <container name="audit-logs"/>
     </storage>
   </wodle>
