.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn about the wodle name="docker-listener" configuration section of ossec.conf, which configures monitoring of Docker container events.

.. _reference_ossec_wodle_docker:

wodle name="docker-listener"
===============================

Prerequisite: the Docker listener module needs Python 3 and the Python Docker package on the Wazuh agent, as described in :ref:`Monitoring Docker environments <monitoring_docker_configuration>`. The module isn't available on Windows: a Windows agent ignores the section with a warning.

.. topic:: XML section name

   .. code-block:: xml

      <wodle name="docker-listener">
      </wodle>

Configures the Docker listener module, which collects Docker events on the Wazuh agent host. Add this section to the Wazuh agent configuration to enable it.

Options
-------

Main options

- `attempts`_
- `disabled`_

Scheduling options

- `run_on_start`_
- `interval`_
- `day`_
- `wday`_
- `time`_

attempts
^^^^^^^^

Number of attempts to execute the module.

+----------------------+---------------------+
| **Default value**    | 5                   |
+----------------------+---------------------+
| **Allowed values**   | A positive number   |
+----------------------+---------------------+

disabled
^^^^^^^^

Disable the Docker module.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

run_on_start
^^^^^^^^^^^^^

Runs the Docker listener as soon as the Wazuh agent starts.

+----------------------+-----------+
| **Default value**    | no        |
+----------------------+-----------+
| **Allowed values**   | yes, no   |
+----------------------+-----------+

interval
^^^^^^^^

Waiting time to rerun the module in case it fails.

+----------------------+----------------------------------------------------------------------------------------------+
| **Default value**    | 1m                                                                                           |
+----------------------+----------------------------------------------------------------------------------------------+
| **Allowed values**   | A positive number with a suffix character indicating a time unit, such as, s (seconds), m    |
|                      | (minutes), h (hours), d (days), M (months).                                                  |
+----------------------+----------------------------------------------------------------------------------------------+

day
^^^

Day of the month to start the Docker listener.

+----------------------+----------------------------+
| **Default value**    | n/a                        |
+----------------------+----------------------------+
| **Allowed values**   | Day of the month [1..31]   |
+----------------------+----------------------------+

.. note::
   When the ``day`` option is set, the interval value must be a multiple of months. By default, the interval is set to a month.

wday
^^^^

Day of the week to start the Docker listener. This option is **not compatible** with the day option.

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

Time of the day to start the Docker listener, in the hh:mm format.

+----------------------+-----------------------+
| **Default value**    | n/a                   |
+----------------------+-----------------------+
| **Allowed values**   | Time of day [hh:mm]   |
+----------------------+-----------------------+

.. note::
   When only the ``time`` option is set, the interval value must be a multiple of days or weeks. By default, the interval is set to a day.

Example of configuration
----------------------------

.. code-block:: xml

   <wodle name="docker-listener">
     <interval>10m</interval>
     <attempts>5</attempts>
     <run_on_start>no</run_on_start>
     <disabled>no</disabled>
   </wodle>
