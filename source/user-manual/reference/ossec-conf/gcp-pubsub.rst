.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the gcp-pubsub configuration section of ossec.conf, which configures collection of logs from a Google Cloud Pub/Sub subscription.

.. _reference_ossec_gcp_pubsub:

gcp-pubsub
==========

Prerequisite: the Google Cloud integration runs on a Wazuh agent and needs Python 3 and the Python packages listed in :doc:`Installing dependencies </cloud-security/gcp/prerequisites/dependencies>`. The module isn't available on Windows: a Windows agent ignores the section with a warning.

.. topic:: XML section name

   .. code-block:: xml

      <gcp-pubsub>
      </gcp-pubsub>

Configures the Google Cloud Pub/Sub module, which pulls logs from a Pub/Sub subscription.

.. note::
   The Wazuh GCP module supports only one gcp-pubsub section per Wazuh configuration file ``<ossec_config>``. To configure more than one service, you need to deploy multiple agents.

Options
-------

Main options

- `enabled`_
- `project_id`_
- `subscription_name`_
- `credentials_file`_
- `max_messages`_
- `num_threads`_
- `logging`_ (deprecated)

Scheduling options

- `pull_on_start`_
- `interval`_
- `day`_
- `wday`_
- `time`_

Main options
------------

enabled
^^^^^^^

Enables or disables the module.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

project_id
^^^^^^^^^^^

Google Cloud project ID. This option is mandatory.

+----------------------+----------------------------------------+
| **Default value**    | n/a                                    |
+----------------------+----------------------------------------+
| **Allowed values**   | Any string indicating the project ID   |
+----------------------+----------------------------------------+

For example ``<project_id>wazuh-dev</project_id>``.

subscription_name
^^^^^^^^^^^^^^^^^^^

Name of the subscription to read from. This option is mandatory.

+----------------------+--------------+
| **Default value**    | n/a          |
+----------------------+--------------+
| **Allowed values**   | Any string   |
+----------------------+--------------+

For example ``<subscription_name>wazuh-name</subscription_name>``.

credentials_file
^^^^^^^^^^^^^^^^^^

Path to the Google Cloud credentials file. It can be an absolute path or a path relative to the Wazuh agent installation directory (``/var/ossec`` on Linux). This option is mandatory.

+----------------------+----------------------------------+
| **Default value**    | n/a                              |
+----------------------+----------------------------------+
| **Allowed values**   | Any path to a credentials file   |
+----------------------+----------------------------------+

For example ``<credentials_file>wodles/gcp-pubsub/credentials.json</credentials_file>``.

max_messages
^^^^^^^^^^^^^

Maximum number of messages pulled in each iteration. This value does not depend on the number of threads used.

+----------------------+---------------------------------------+
| **Default value**    | 100                                   |
+----------------------+---------------------------------------+
| **Allowed values**   | A non-negative integer, digits only   |
+----------------------+---------------------------------------+

num_threads
^^^^^^^^^^^^

Number of threads used to pull in each iteration. The maximum number of messages is divided between all the configured threads.

+----------------------+---------------------------------------+
| **Default value**    | 1                                     |
+----------------------+---------------------------------------+
| **Allowed values**   | A non-negative integer, digits only   |
+----------------------+---------------------------------------+

.. note::
   The number of threads will be truncated to the maximum allowed, depending on the number of CPU cores. The maximum value is ``number_of_physical_cores * 5``.

logging
^^^^^^^

.. deprecated:: 5.0.0

   The module still accepts the ``<logging>`` tag for backward compatibility, but ignores it and logs a debug message saying the setting is skipped. Remove it from the configuration.

Scheduling options
-------------------

pull_on_start
^^^^^^^^^^^^^^

Pull logs on Wazuh agent start or restart. This option is the ``gcp-pubsub`` equivalent of the ``run_on_start`` option of the other modules. When it is set to ``no``, the first pull waits for the configured ``interval``.

+----------------------+-----------+
| **Default value**    | yes       |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

interval
^^^^^^^^

Time interval between module executions.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | 1h                                                                                           |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character indicating a time unit, such as s (seconds), m     |
|                      | (minutes), h (hours), d (days), w (weeks), M (months)                                        |
+----------------------+----------------------------------------------------------------------------------------------+

day
^^^

Day of the month to retrieve logs from GCP.

+----------------------+----------------------------+
| **Default value**    | n/a                        |
+----------------------+----------------------------+
| **Allowed values**   | Day of the month [1..31]   |
+----------------------+----------------------------+

.. note::
   When the ``day`` option is set, the interval value must be a multiple of months. By default, the interval is set to a month.

wday
^^^^

Day of the week to retrieve logs from GCP. This option is **not compatible** with the day option.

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

Time of the day to retrieve logs from GCP. It has to be represented in the format hh:mm. This option is compatible with day or wday options.

+----------------------+-----------------------+
| **Default value**    | n/a                   |
+----------------------+-----------------------+
| **Allowed values**   | Time of day [hh:mm]   |
+----------------------+-----------------------+

.. note::
   When only the ``time`` option is set, the interval value must be a multiple of days or weeks. By default, the interval is set to a day.

Configuration example
------------------------

Linux configuration:

.. code-block:: xml

   <gcp-pubsub>
     <pull_on_start>yes</pull_on_start>
     <interval>1m</interval>
     <project_id>wazuh-dev</project_id>
     <subscription_name>wazuhdns</subscription_name>
     <credentials_file>wodles/gcp-pubsub/credentials.json</credentials_file>
   </gcp-pubsub>
